import asyncio
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from uuid import uuid4

import pytest
from sqlalchemy import text

from backend.ingestion.worker import work
from backend.study import history, intervals, similar
from tests.test_identity import api as fixture
from tests.test_reading import account, claim, client, epub, pdf

api = fixture


@pytest.mark.parametrize(
    ("x", "y", "expected"),
    [
        (
            "Plants use sunlight to make food",
            "Plants produce nutrients using sunshine",
            True,
        ),
        ("Reading improves memory", "Books reduce stress", False),
        ("Practice improves recall", "Repetition strengthens memory", True),
        ("", "", False),
    ],
)
def test_similarity(x, y, expected):
    assert similar(x, y) == expected


def test_duration():
    line = [["active", 0], ["paused", 30], ["active", 60], ["ended", 75]]
    assert intervals(line, 140) == {"active": 45, "paused": 30, "interrupted": 0}
    r = SimpleNamespace(
        timeline=[["active", 0]],
        updated=datetime.fromtimestamp(20, UTC),
        state="active",
    )
    assert intervals(history(r, 160), 160) == {
        "active": 110,
        "paused": 0,
        "interrupted": 50,
    }


def test_study(api, monkeypatch):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)

            async def create(title):
                key = (
                    await a.post(
                        "/api/v1/library/books/manual",
                        json={"title": title, "pages": 5},
                    )
                ).json()["id"]
                return "/api/v1/reading/" + key

            path = await create("Ocean")
            other = await create("Cloud")
            url = path + "/study"
            edition = (await a.get(path)).json()["edition"]

            async def state():
                return (await a.get(url)).json()

            now = datetime.now(UTC)
            monkeypatch.setattr("backend.study.instant", lambda db: now)
            start = {
                "action": "start",
                "mode": "physical",
                "id": str(uuid4()),
                "revision": 0,
            }

            async def act(action, rev, c=a):
                return await c.post(
                    url + "/session", json=start | {"action": action, "revision": rev}
                )

            assert (await act("start", 0)).status_code == 200
            assert (await act("start", 0)).status_code == 200
            assert (await act("pause", 1, b)).status_code == 404
            assert (
                await a.post(
                    other + "/study/session", json=start | {"id": str(uuid4())}
                )
            ).status_code == 409
            note = {
                "body": "Practice improves recall",
                "concept": "Memory",
                "quote": "Sample",
                "unit": 2,
                "edition": edition,
            }
            assert (await b.post(url + "/notes", json=note)).status_code == 404
            assert (
                await a.post(url + "/notes", json=note | {"unit": 6})
            ).status_code == 409
            key = (await a.post(url + "/notes", json=note)).json()["id"]
            assert (await b.get(url)).status_code == 404
            assert (await a.get(other + "/study")).json()["notes"] == []
            result = (
                await a.post(
                    url + "/notes",
                    json=note | {"body": "Repetition strengthens memory"},
                )
            ).json()
            assert result["similar"] == [key]
            assert (await state())["notes"][0]["session"] == start["id"]
            edit = note | {"id": key, "revision": 1, "body": "Revised"}
            assert (await a.post(url + "/notes", json=edit)).status_code == 200
            assert (await a.post(url + "/notes", json=edit)).status_code == 409
            delete = url + "/notes/" + key + "/delete/2"
            assert (await b.post(delete, json={})).status_code == 404
            assert (await a.post(delete, json={})).status_code == 200
            assert [v["id"] for v in (await state())["notes"]] == [result["id"]]
            ev = claim(edition=edition, minutes=4)
            for _ in range(2):
                assert (await a.post(path + "/events", json=ev)).status_code == 200
            now += timedelta(seconds=30)
            assert sorted(
                r.status_code
                for r in await asyncio.gather(act("pause", 1), act("pause", 1))
            ) == [200, 409]
            now += timedelta(seconds=10)
            assert (await act("resume", 2)).status_code == 200
            now += timedelta(seconds=100)
            assert (await state())["sessions"][0]["state"] == "interrupted"
            assert (await act("pulse", 3)).status_code == 409
            assert (await act("resume", 3)).status_code == 200
            now += timedelta(seconds=5)
            assert (await act("end", 4)).status_code == 200
            s = (await state())["sessions"][0]
            assert s["events"] == [ev["id"]] and s["reported"] == 4
            assert s["seconds"] == {"active": 125, "paused": 10, "interrupted": 10}
            assert (await a.get(path)).json()["physical"]["unique"] == 2
            assert (await act("resume", 5)).status_code == 409
            start["id"] = str(uuid4())
            assert (await act("start", 0)).status_code == 200
            assert (await act("cancel", 1)).status_code == 200
            with api.state.engine.connect() as conn:
                assert not conn.scalar(
                    text(
                        "select has_table_privilege('study_sessions','DELETE,TRUNCATE')"
                    )
                )
                assert not conn.scalar(
                    text("select has_column_privilege('annotations','anchor','UPDATE')")
                )

    asyncio.run(run())


@pytest.mark.parametrize("kind", ["pdf", "epub"])
def test_anchor(api, kind):
    async def run():
        async with client(api) as a:
            await account(a)
            lib = "/api/v1/library/books"
            key = (await a.post(lib + "/manual", json={"title": "River"})).json()["id"]
            path = "/api/v1/reading/" + key
            raw, mime = (
                (pdf("Native"), "application/pdf")
                if kind == "pdf"
                else (epub(), "application/epub+zip")
            )
            doc = (
                await a.post(
                    lib + "/" + key + "/documents",
                    files={"file": ("file." + kind, raw, mime)},
                    data={"permission": "local"},
                )
            ).json()["id"]
            assert work(api.state.engine)
            m = (await a.get(path + "/files/" + doc)).json()
            data = {
                "kind": "highlight",
                "edition": (await a.get(path)).json()["edition"],
                "unit": 1,
                "document": doc,
                "stamp": m["stamp"],
                "block": int(kind == "epub"),
                "quote": "Water" if kind == "epub" else "",
            }
            url = path + "/study"
            for change in [{"quote": "Invented"}, {"stamp": "0" * 64}]:
                assert (
                    await a.post(url + "/notes", json=data | change)
                ).status_code == 409
            assert (await a.post(url + "/notes", json=data)).status_code == 200
            assert (await a.get(url)).json()["notes"][0]["valid"]
            assert (
                await a.post("/api/v1/documents/" + doc, json={"action": "remove"})
            ).status_code == 200
            assert not (await a.get(url)).json()["notes"][0]["valid"]

    asyncio.run(run())
