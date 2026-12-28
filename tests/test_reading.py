import asyncio
from datetime import date, timedelta
from time import perf_counter
from types import SimpleNamespace
from uuid import uuid4

import pytest
from pydantic import ValidationError
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from backend.ingestion.worker import work
from backend.reading.domain import Claim, coverage, pace
from tests.evaluate_documents import epub, pdf
from tests.test_identity import api as identity_api
from tests.test_identity import client, details, login, register

api = identity_api


def claim(**extra):
    return {
        "id": str(uuid4()),
        "edition": "0" * 64,
        "first": 1,
        "last": 2,
        "day": str(date.today()),
        "confirmed": True,
    } | extra


@pytest.mark.parametrize(
    "patch",
    [
        {"first": 0},
        {"last": 100001},
        {"last": -1},
        {"minutes": 0},
        {"minutes": -2},
        {"first": 3},
        {"confirmed": False},
        {"day": "3000-01-01"},
        {"day": "2026-02-30"},
        {"minutes": 721},
        {"active": 90},
        {"printed": 1},
        {"document": str(uuid4())},
        {"owner": str(uuid4())},
    ],
)
def test_invalid(patch):
    with pytest.raises(ValidationError):
        Claim.model_validate(claim(**patch))


def test_intervals():
    assert coverage([(1, 20), (15, 30), (1, 20)], 30)["unique"] == 30
    g = coverage([(31, 40), (1, 10)], 50)
    assert (g["continuous"], g["unique"], g["unread"], g["percent"]) == (
        10,
        20,
        [[11, 30], [41, 50]],
        40,
    )
    assert coverage([(2, 3)], None)["remaining"] is None
    assert coverage([(1, 2), (3, 5)], 5)["percent"] == 100


@pytest.mark.parametrize(
    ("units", "minutes", "rate"),
    [(10, 20, 30), (2, 4, 30), (1, None, None), (500, 1, None), (1, 720, None)],
)
def test_pace(units, minutes, rate):
    row = SimpleNamespace(
        first=1, last=units, document=None, payload={"minutes": minutes}
    )
    p = pace(row)
    assert (p and p["per_hour"]) == rate
    row.document = uuid4()
    row.payload = {"active": 30}
    assert pace(row) is None
    row.payload = {"active": 120}
    row.last = 1
    assert pace(row) == {
        "units": 1,
        "seconds": 120,
        "per_hour": 30,
        "source": "visible interaction estimate",
    }


async def account(c):
    creds = details()
    await register(c, creds)
    return (await login(c, creds)).json()["id"]


def test_events(api):
    async def run():
        async with client(api) as a, client(api) as b:
            base = "/api/v1/reading/"
            assert (await a.get(base + str(uuid4()))).status_code == 401
            owner = await account(a)
            await account(b)

            async def create(**extra):
                return (
                    await a.post(
                        "/api/v1/library/books/manual", json={"title": "Test"} | extra
                    )
                ).json()["id"]

            book = await create(pages=40, edition="A")
            other = await create(edition="B")
            path = base + book

            async def state():
                return (await a.get(path)).json()

            edition = (await state())["edition"]
            raw = claim(edition=edition, minutes=20, last=10)

            async def save(data, c=a):
                return await c.post(path + "/events", json=data)

            assert (await b.get(path)).status_code == 404
            assert (await save(raw, b)).status_code == 404
            assert (await save(raw | {"last": 41})).status_code == 422
            assert (await save(raw | {"edition": "1" * 64})).status_code == 409
            unknown = (await a.get(base + other)).json()
            assert (await a.post(base + other + "/events", json=raw)).status_code == 409
            res = await a.post(
                base + other + "/events", json=claim(edition=unknown["edition"])
            )
            assert res.json()["summary"]["physical"]["percent"] is None
            concurrent = await asyncio.gather(save(raw), save(raw))
            assert sorted(x.json()["replayed"] for x in concurrent) == [False, True]
            assert (await save(raw | {"last": 11})).status_code == 409
            assert (await state())["claims"][0]["pace"]["per_hour"] == 30
            start = perf_counter()
            duplicate = (await save(claim(edition=edition, first=7, last=15))).json()
            print("Progress ms", round((perf_counter() - start) * 1000, 2))
            assert duplicate["summary"]["physical"]["unique"] == 15
            assert (await state())["physical"]["remaining"] == 25
            undo = {
                "id": str(uuid4()),
                "undo": raw["id"],
                "edition": edition,
                "confirmed": True,
            }
            assert (await save(undo, b)).status_code == 404
            assert (await save(undo)).status_code == 200
            assert (await save(undo)).json()["replayed"]
            assert (await save(undo | {"id": str(uuid4())})).status_code == 409
            now = await state()
            assert now["physical"]["continuous"] == 0 and now["physical"]["unique"] == 9
            assert now["claims"][0]["pace"] is None
            with api.state.engine.begin() as c:
                assert (
                    c.scalar(
                        text("select count(*) from reading_events where book=:b"),
                        {"b": book},
                    )
                    == 3
                )
                assert not c.scalar(
                    text(
                        "select has_table_privilege('reading_events','UPDATE,DELETE,TRUNCATE')"
                    )
                )
                assert not c.scalar(
                    text(
                        "select has_column_privilege('reading_positions','owner','UPDATE')"
                    )
                )
                with pytest.raises(IntegrityError), c.begin_nested():
                    c.execute(
                        text(
                            "insert into reading_events select * from reading_events where book=:b"
                        ),
                        {"b": book},
                    )
                with pytest.raises(IntegrityError), c.begin_nested():
                    c.execute(
                        text(
                            "insert into reading_events(owner,book,id,stamp,first,last,payload) values (:u,:b,:id,:s,1,1,'{}')"
                        ),
                        {"u": owner, "b": uuid4(), "id": uuid4(), "s": edition},
                    )
            assert (await state()) == now

    asyncio.run(run())


def test_bad_storage():
    from backend.reading.api import Rejection, resource

    row = SimpleNamespace(original=b"changed", checksum="0" * 64)
    db = SimpleNamespace(execute=lambda _: SimpleNamespace(first=lambda: row))
    with pytest.raises(Rejection, match="integrity"):
        resource(db, uuid4(), uuid4(), uuid4(), "0" * 64)


@pytest.mark.parametrize("expired", [True, False])
def test_reader_session(api, expired):
    from datetime import UTC, datetime

    from sqlalchemy import update

    from backend.database import pool
    from backend.localdb import local_url
    from backend.models import LoginSession
    from backend.security import digest

    async def run():
        async with client(api) as a:
            await account(a)
            cookie = a.cookies.get("biblion_local")
            if expired:
                db = pool(local_url("test", owner=True))
                now = datetime.now(UTC)
                with db.begin() as c:
                    assert c.scalar(text("select current_database()")) == "biblion_test"
                    c.execute(
                        update(LoginSession)
                        .where(LoginSession.token_digest == digest(cookie))
                        .values(
                            created_at=now - timedelta(days=2),
                            expires_at=now - timedelta(days=1),
                        )
                    )
                db.dispose()
            else:
                assert (await a.post("/api/v1/auth/logout", json={})).status_code == 200
                a.cookies.set("biblion_local", cookie)
            assert (
                await a.get(f"/api/v1/reading/{uuid4()}/files/{uuid4()}/1")
            ).status_code == 401

    asyncio.run(run())


def test_reader(api):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            lib = "/api/v1/library/books"
            book = (await a.post(lib + "/manual", json={"title": "River"})).json()["id"]
            path = "/api/v1/reading/" + book
            edition = (await a.get(path)).json()["edition"]
            assert (await a.get(path + "/files/" + str(uuid4()))).status_code == 404
            for kind, body, mime in [
                ("pdf", pdf("First page", "Second page"), "application/pdf"),
                ("epub", epub(), "application/epub+zip"),
            ]:
                res = await a.post(
                    lib + "/" + book + "/documents",
                    files={"file": ("file." + kind, body, mime)},
                    data={"permission": "local"},
                )
                assert res.status_code == 202
                doc = res.json()["id"]
                assert work(api.state.engine)
                url = path + "/files/" + doc
                assert (await b.get(url + "/1")).status_code == 404
                data = (await a.get(url)).json()
                assert data["count"] == 2
                assert (await a.get(url + "/3")).status_code == 422
                assert (
                    await a.get(url + "/1", headers={"Range": "bytes=0-3"})
                ).status_code == 416
                content = await a.get(url + "/1")
                assert content.headers["cache-control"] == "no-store"
                assert "hidden()" not in content.text
                if kind == "epub":
                    assert "Water flows east." in content.text
                else:
                    assert content.json()["png"].startswith("iVBOR")
                move = {
                    "stamp": data["stamp"],
                    "revision": 0,
                    "unit": 2,
                    "block": int(kind == "epub"),
                }

                async def post(p=move, c=a, route=url):
                    return await c.post(route + "/position", json=p)

                assert (await post(move, b)).status_code == 404
                for change in [{"unit": 3}, {"block": 10000}, {"stamp": "0" * 64}]:
                    assert (await post(move | change)).status_code in (409, 422)
                assert sorted(
                    r.status_code for r in await asyncio.gather(post(), post())
                ) == [200, 409]
                assert (await a.get(url)).json()["unit"] == 2
                assert (await a.get(path)).json()["physical"]["unique"] == (
                    0 if kind == "pdf" else 1
                )
                event = claim(
                    edition=edition,
                    document=doc,
                    stamp=data["stamp"],
                    first=2,
                    last=2,
                    printed=20,
                )
                response = await a.post(path + "/events", json=event)
                if kind == "epub":
                    assert response.status_code == 422
                else:
                    assert response.json()["summary"]["physical"]["ranges"] == [
                        [20, 20]
                    ]
                    assert (
                        await a.post(
                            path + "/events",
                            json=event | {"printed": 1, "id": str(uuid4())},
                        )
                    ).status_code == 409
                event = event | {
                    "id": str(uuid4()),
                    "printed": None,
                    "active": 90 if kind == "pdf" else None,
                }
                assert (await a.post(path + "/events", json=event)).status_code == 200
                if kind == "pdf":
                    assert (
                        await a.post(
                            path + "/events", json=event | {"id": str(uuid4())}
                        )
                    ).status_code == 409
                assert (await a.get(url)).json()["revision"] == 1
                assert (
                    await a.post("/api/v1/documents/" + doc, json={"action": "remove"})
                ).status_code == 200
                assert (await a.get(url)).status_code == 404

    asyncio.run(run())


def test_replan(api):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            book = (
                await a.post(
                    "/api/v1/library/books/manual", json={"title": "Short", "pages": 10}
                )
            ).json()["id"]
            path = "/api/v1/reading/" + book
            edition = (await a.get(path)).json()["edition"]
            plans = "/api/v1/plans/"
            second = (
                await a.post(
                    "/api/v1/library/books/manual",
                    json={"title": "Parallel", "pages": 1},
                )
            ).json()["id"]
            req = {
                "start": str(date.today() + timedelta(days=2)),
                "timezone": "UTC",
                "week": [30] * 7,
                "books": [
                    {"book": book, "days": 1},
                    {"book": second, "days": 1, "pace": 60, "support": False},
                ],
            }

            async def commit(data, p):
                return await a.post(
                    plans + "confirm",
                    json={
                        "inputs": data,
                        "expires": p["expires"],
                        "signature": p["signature"],
                    },
                )

            saved = await commit(
                req, (await a.post(plans + "preview", json=req)).json()
            )
            assert saved.status_code == 201
            assert (await b.post(path + "/revision", json={})).status_code == 404

            async def revision():
                return await a.post(path + "/revision", json={})

            async def report(**fields):
                return await a.post(
                    path + "/events", json=claim(edition=edition, **fields)
                )

            await report(first=4, last=5)
            assert (await revision()).status_code == 409
            await report(first=1, last=3)
            rev = (await revision()).json()
            assert rev["inputs"]["books"][0]["offset"] == 5
            assert sorted(
                x["units"] for x in rev["preview"]["result"]["summaries"]
            ) == [1, 5]
            assert rev["inputs"]["books"][1]["book"] == second
            await report(first=6, last=6, minutes=30)
            assert (await commit(rev["inputs"], rev["preview"])).status_code == 409
            assert (await revision()).json()["preview"]["result"][
                "status"
            ] == "infeasible"
            assert (await a.get(plans[:-1])).json() == [saved.json()]

    asyncio.run(run())
