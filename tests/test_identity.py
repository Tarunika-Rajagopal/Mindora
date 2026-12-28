import asyncio
from datetime import UTC, datetime, timedelta
from secrets import token_urlsafe
from uuid import uuid4

import httpx
import pytest
from pydantic import ValidationError
from sqlalchemy import func, select, text, update
from sqlalchemy.orm import Session

from backend.config import Settings
from backend.database import pool
from backend.localdb import local_url
from backend.main import create_app
from backend.models import LoginSession, User
from backend.security import digest

BASE = "/api/v1/auth/"
ORIGIN = "http://127.0.0.1:3000"
HEADERS = {"Origin": ORIGIN, "X-Biblion-Request": "1"}


@pytest.fixture
def api():
    app = create_app(Settings(environment="test"))
    engine = app.state.engine
    with engine.connect() as conn:
        assert tuple(
            conn.execute(
                text("SELECT current_database(),current_user,inet_server_port()")
            ).one()
        ) == ("biblion_test", "biblion_test_app", 55432)
    yield app
    assert engine.pool.checkedout() == 0
    engine.dispose()


def client(api):
    return httpx.AsyncClient(
        transport=httpx.ASGITransport(app=api), base_url=ORIGIN, headers=HEADERS
    )


def details():
    return {"email": f"{uuid4().hex}@example.org", "password": token_urlsafe(32)}


async def register(c, data, name="Reader"):
    r = await c.post(BASE + "register", json={**data, "display_name": name})
    assert r.status_code == 202
    return r.json()


async def login(c, data):
    r = await c.post(BASE + "login", json=data)
    assert r.status_code == 200
    assert set(r.json()) == {"email", "id", "display_name"}
    return r


def test_production_guards():
    for origin in (ORIGIN, "https://example.org"):
        with pytest.raises(ValidationError):
            Settings(environment="production", origin=origin)
    with pytest.raises(ValidationError):
        Settings(lifetime=0)
    with pytest.raises(ValidationError):
        Settings(
            environment="production",
            origin="https://example.org",
            database="postgresql://localhost/db",
        )
    settings = Settings(
        environment="production",
        origin="https://example.org",
        database=f"postgresql+psycopg://runtime:{token_urlsafe()}@db.example.org/app?sslmode=verify-full",
    )
    assert settings.secure and settings.cookie.startswith("__Host-")


def test_salts(api):
    password = token_urlsafe()
    h = api.state.security.hasher
    first, second = h.hash(password), h.hash(password)
    assert first != second and first.startswith("$argon2id$") and password not in first
    assert h.verify(first, password)


def test_invalid_inputs_and_logging(api, caplog):
    async def run():
        async with client(api) as c:
            data = details()
            for bad in (
                {"email": "not-an-email"},
                {"password": "short"},
                {"password": "a" * 257},
                {"password": " " * 16},
                {"display_name": "  "},
                {"user_id": str(uuid4())},
                {"email": "' OR TRUE --"},
            ):
                r = await c.post(
                    BASE + "register", json={**data, "display_name": "Reader", **bad}
                )
                assert r.status_code == 422
                assert set(r.json()) == {"request_id", "code", "message"}
                assert r.headers["x-request-id"] == r.json()["request_id"]
                assert data["password"] not in r.text + caplog.text
            assert (
                await c.post(BASE + "login", json={"password": "x" * 9000})
            ).status_code == 413
            data["password"] = "ä" * 256
            await register(c, data, "O'Neil")
            r = await login(c, data)
            assert r.json()["display_name"] == "O'Neil"
            assert (
                data["email"] not in caplog.text and data["password"] not in caplog.text
            )
            assert c.cookies.get("biblion_local") not in caplog.text
            assert "request_id=" in caplog.text

    asyncio.run(run())


def test_concurrent_registration(api):
    data = details()

    async def run():
        async with client(api) as a, client(api) as b:
            one, two = await asyncio.gather(
                register(a, data), register(b, {**data, "email": data["email"].upper()})
            )
            assert one == two
            assert await register(a, {**data, "password": token_urlsafe()}) == one
            await login(a, data)

    asyncio.run(run())
    with Session(api.state.engine) as db:
        assert (
            db.scalar(
                select(func.count())
                .select_from(User)
                .where(User.email == data["email"])
            )
            == 1
        )


def test_owner_and_generic_denial(api):
    async def run():
        async with client(api) as a, client(api) as b:
            x, y = details(), details()
            assert (await a.get(BASE + "me")).status_code == 401
            await register(a, x, "A")
            await register(b, y, "B")
            first = (await login(a, x)).json()
            second = (await login(b, y)).json()
            assert first["id"] != second["id"]
            denied = await a.post(BASE + "login", json={**y, "password": x["password"]})
            unknown = await a.post(BASE + "login", json=details())
            assert denied.status_code == unknown.status_code == 401
            for field in ("code", "message"):
                assert denied.json()[field] == unknown.json()[field]
            assert (
                await a.get(BASE + "me", params={"user_id": second["id"]})
            ).status_code == 422
            assert (
                await a.get(BASE + "me", headers={"X-User-ID": second["id"]})
            ).json() == first
            assert (await a.get(BASE + "me/" + second["id"])).status_code == 404
            spoof = await a.post(BASE + "logout", json={"user_id": second["id"]})
            assert spoof.status_code == 422
            assert (await a.post(BASE + "logout", json={})).status_code == 200
            assert (await b.get(BASE + "me")).json() == second

    asyncio.run(run())


def test_rotation_revocation_and_storage(api):
    async def run():
        async with client(api) as c:
            data = details()
            await register(c, data)
            first = await login(c, data)
            cookie = first.headers["set-cookie"].lower()
            assert all(
                s in cookie
                for s in ("httponly", "samesite=lax", "max-age=28800", "path=/")
            )
            assert "domain=" not in cookie
            old = c.cookies.get("biblion_local")
            await login(c, data)
            new = c.cookies.get("biblion_local")
            assert new != old
            with Session(api.state.engine) as db:
                user = db.scalar(select(User).where(User.email == data["email"]))
                assert (
                    user.password_hash.startswith("$argon2id$")
                    and data["password"] not in user.password_hash
                )
                row = db.scalar(
                    select(LoginSession).where(LoginSession.token_digest == digest(new))
                )
                assert (
                    row.user_id == user.id and bytes(row.token_digest) != new.encode()
                )
            for token in (old, new[:-1] + ("a" if new[-1] != "a" else "b")):
                assert (
                    await c.get(
                        BASE + "me", headers={"cookie": "biblion_local=" + token}
                    )
                ).status_code == 401
            assert (await c.get(BASE + "me")).status_code == 200
            r = await c.post(BASE + "logout", json={})
            assert "Max-Age=0" in r.headers["set-cookie"]
            assert (
                await c.get(BASE + "me", headers={"cookie": "biblion_local=" + new})
            ).status_code == 401

    asyncio.run(run())


def test_expiration(api):
    async def run():
        async with client(api) as c:
            data = details()
            await register(c, data)
            await login(c, data)
            owner = pool(local_url("test", owner=True))
            now = datetime.now(UTC)
            with owner.begin() as conn:
                assert conn.scalar(text("select current_database()")) == "biblion_test"
                conn.execute(
                    update(LoginSession)
                    .where(
                        LoginSession.token_digest
                        == digest(c.cookies.get("biblion_local"))
                    )
                    .values(
                        created_at=now - timedelta(days=2),
                        expires_at=now - timedelta(days=1),
                    )
                )
            owner.dispose()
            assert (await c.get(BASE + "me")).status_code == 401

    asyncio.run(run())


def test_csrf_and_cors(api):
    async def run():
        async with client(api) as c:
            data = details()
            await register(c, data)
            await login(c, data)
            for headers in (
                {"origin": "https://other.example"},
                {"X-Biblion-Request": "0"},
            ):
                r = await c.post(BASE + "logout", headers=headers, json={})
                assert (
                    r.status_code == 403
                    and "access-control-allow-origin" not in r.headers
                )
            assert (await c.get(BASE + "me")).status_code == 200
            c.headers.clear()
            assert (await c.post(BASE + "login", json=data)).status_code == 403

    asyncio.run(run())


def test_throttle(api):
    async def run():
        async with client(api) as c:
            data = details()
            for _ in range(8):
                assert (await c.post(BASE + "login", json=data)).status_code == 401
            assert (await c.post(BASE + "login", json=data)).status_code == 429

    asyncio.run(run())


def test_readiness_and_failure(api):
    async def run():
        async with client(api) as c:
            assert (await c.get("/api/v1/health/ready")).status_code == 200
            api.state.engine.dispose()
            api.state.engine = pool(local_url("test").set(port=1))
            assert (await c.get("/health")).json() == {"status": "ok"}
            for path in ("/api/v1/health/ready", BASE + "me"):
                r = await c.get(
                    path, headers={"cookie": "biblion_local=" + token_urlsafe(32)}
                )
                assert (
                    r.status_code == 503
                    and "postgres" not in r.text
                    and "127.0" not in r.text
                )

    asyncio.run(run())


def test_private_library(api):
    from backend.catalog.providers import observation
    from backend.catalog.search import Search

    class Fixture:
        name = "openlibrary"

        def search(self, query):
            assert query.title == "Austen"
            return [
                observation(
                    self.name,
                    record,
                    "Pride and Prejudice",
                    ids=["0141439513"],
                    pages=pages,
                )
                for record, pages in [("OL1M", 435), ("OL2M", 440)]
            ]

    async def run():
        books = "/api/v1/library/books"
        manual = books + "/manual"
        search = "/api/v1/books/search"
        api.state.catalog = Search([])
        async with client(api) as a, client(api) as b:
            for path, payload in [
                (manual, {"title": "Book"}),
                (search, {"author": "Austen"}),
                (books, {"candidate_id": str(uuid4())}),
            ]:
                assert (await a.post(path, json=payload)).status_code == 401
            assert (await a.get(books)).status_code == 401
            for c in (a, b):
                data = details()
                await register(c, data)
                await login(c, data)
            assert (await a.post(search, json={"author": "Austen"})).status_code == 503
            for key in ("owner_id", "file", "source_url", "origin", "text"):
                assert (
                    await a.post(manual, json={"title": "Book", key: "forged"})
                ).status_code == 422
            result = await a.post(
                manual, json={"title": "Private", "authors": ["Reader"]}
            )
            assert result.status_code == 201
            private = result.json()
            assert private["origin"] == "manual" and private["record"] is None
            assert (await b.get(books + "/" + private["id"])).status_code == 404
            assert (await b.get(books)).json() == []
            api.state.catalog = Search([Fixture()])
            assert (
                await a.post(search, json={"isbn": "0141439514"})
            ).status_code == 422
            items = (await a.post(search, json={"title": "Austen"})).json()["items"]
            assert len(items) == 2
            choice = {"candidate_id": items[0]["id"]}
            assert (await b.post(books, json=choice)).status_code == 404
            assert (await a.post(books, json={**choice, "pages": 3})).status_code == 422
            saved = await a.post(books, json=choice)
            assert saved.status_code == 201
            book = saved.json()
            assert book["id"] != choice["candidate_id"]
            assert {**book, "id": choice["candidate_id"]} == items[0]
            assert book["source_url"] == "https://openlibrary.org/books/OL1M"
            assert book["pages"] == 435 and any("440" in v for v in book["competing"])
            assert (await a.post(books, json=choice)).status_code == 409
            same = {"title": "Private copy", "isbn": "9780141439518"}
            assert (await a.post(manual, json=same)).status_code == 409
            assert (await b.post(manual, json=same)).status_code == 201
            api.state.catalog = Search([])
            assert (await a.get(books + "/" + book["id"])).json() == book
            assert (await b.get(books + "/" + book["id"])).status_code == 404
            assert (await a.get(books)).json() == [book, private]
            assert (await a.get(books + "/page/2")).json() == []
            assert len((await b.get(books)).json()) == 1

    asyncio.run(run())
