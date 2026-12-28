import asyncio
from datetime import date, timedelta

from backend.recovery import eligibility
from tests.test_identity import api as fixture
from tests.test_quiz import account, client, setup
from tests.test_reading import claim

api = fixture


def test_gap():
    today = date.today()
    info = {"physical": {"remaining": 1}, "sources": [], "claims": []}
    assert not eligibility(info, "active", today)["offer"]
    for days in [1, 6, 7, 90]:
        info["claims"] = [{"day": str(today - timedelta(days=days))}]
        for state in ["active", "paused", "discontinued", "completed"]:
            assert eligibility(info, state, today)["offer"] == (
                state == "active" and days >= 7
            )
    info["physical"]["remaining"] = 0
    assert not eligibility(info, "active", today)["offer"]


def test_recovery(api, monkeypatch):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            old = str(date.today() - timedelta(days=31))
            monkeypatch.setattr(
                "tests.test_quiz.claim", lambda **kw: claim(day=old, **kw)
            )
            path, _q, _ = await setup(api, a)
            url = path + "/recovery"
            assert (await b.get(url)).status_code == 404
            before = (await a.get(path)).json()
            r = (await a.get(url)).json()
            assert (
                r["offer"]
                and r["position"] == 5
                and r["recap"]
                and "Ravi" not in str(r)
            )
            assert (await a.get(url)).json() == r
            assert (await a.get(path)).json() == before
            key = (
                await a.post(
                    "/api/v1/library/books/manual", json={"title": "Paper", "pages": 10}
                )
            ).json()["id"]
            other = "/api/v1/reading/" + key
            assert not (await a.get(other + "/recovery")).json()["offer"]
            edition = (await a.get(other)).json()["edition"]
            assert (
                await a.post(
                    other + "/events", json=claim(day=old, edition=edition, last=11)
                )
            ).status_code >= 400
            assert (
                await a.post(other + "/events", json=claim(day=old, edition=edition))
            ).status_code == 200
            paper = (await a.get(other + "/recovery")).json()
            assert paper["position"] == 2 and not paper["recap"]
            assert (await a.get(url)).json() == r

    asyncio.run(run())
