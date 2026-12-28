import asyncio
from uuid import uuid4

from backend.dashboard import totals
from tests.test_identity import api as fixture
from tests.test_quiz import account, client, setup
from tests.test_reading import claim

api = fixture


def test_history():
    assert totals([{"duration": i, "day": i % 30} for i in range(4000)]) == {
        "days": 30,
        "seconds": 7998000,
    }


def test_dashboard(api):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            url = "/api/v1/dashboard"
            assert (await a.post(url, json={"books": []})).json()["books"] == []
            path, _, _ = await setup(api, a)
            key = (
                await a.post(
                    "/api/v1/library/books/manual", json={"title": "Print", "pages": 10}
                )
            ).json()["id"]
            ids = {"books": [key, path.split("/")[-1], key]}
            assert (await b.post(url, json=ids)).status_code == 404
            other = "/api/v1/reading/" + key
            edition = (await a.get(other)).json()["edition"]
            data = {"mode": "physical", "id": str(uuid4())}
            for i, action in enumerate(["start", "end"]):
                assert (
                    await a.post(
                        other + "/study/session",
                        json=data | {"action": action, "revision": i},
                    )
                ).status_code == 200
            assert (
                await a.post(other + "/events", json=claim(edition=edition, minutes=5))
            ).status_code == 200
            x, y = (await a.post(url, json=ids)).json()["books"]
            assert (
                x["seconds"] == 300
                and x["completed"] == 1
                and x["physical"]["unique"] == 2
            )
            assert (
                not y["completed"]
                and y["documents"][0]["coverage"]["unique"] == 5
                and y["concepts"]
            )

    asyncio.run(run())
