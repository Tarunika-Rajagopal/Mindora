import asyncio
from uuid import uuid4

from backend.practice import assess
from tests.test_identity import api as fixture
from tests.test_quiz import account, client, setup

api = fixture


def test_rubric():
    for answer, expected in [
        ("maybe", "uncertain"),
        ("I like dogs and cats", "unlinked"),
        ("I like water very much", "partial"),
        ("I test water because it flows", "supported structure"),
    ]:
        result = assess("water", "flows", "Flows", answer)
        assert result["recall"] and result["application"] == expected
        assert result == assess("water", "flows", "Flows", answer)
    assert not assess("water", "flows", "east", "no")["recall"]


def test_teach(api):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            path, q, _ = await setup(api, a)
            url = path + "/practice"
            assert (await b.post(url, json=q)).status_code == 404
            assert (await a.post(url, json=q | {"final": True})).status_code == 409
            assert (await a.post(url, json=q | {"goal": "invent"})).status_code == 422
            assert "Ravi" not in (await a.post(url, json=q)).text
            path, q, _ = await setup(api, a, "Done", 7)
            url = path + "/practice"
            before = (await a.get(path)).json()
            q.update(final=True, goal="Programming")
            task = (await a.post(url, json=q)).json()["task"]
            assert "pseudocode" in task["exercise"]
            data = q | {
                "id": str(uuid4()),
                "ref": task["ref"],
                "method": "oral",
                "response": "I test water because it flows",
                "recall": "flows",
                "confirmed": True,
            }
            submit = url + "/answer"
            assert (await b.post(submit, json=data)).status_code == 404
            assert (
                await a.post(submit, json=data | {"ref": "0" * 64})
            ).status_code == 422
            result = (await a.post(submit, json=data)).json()
            assert result["recall"] and "MiniLM" in result["selection"]
            assert result == (await a.post(submit, json=data)).json()
            assert (
                await a.post(submit, json=data | {"response": "different"})
            ).status_code == 409
            check = (await a.post(url, json=q)).json()
            assert len(check["history"]) == 1 and check["task"]["level"] == "challenge"
            other = (
                await a.post(
                    submit, json=data | {"id": str(uuid4()), "method": "written"}
                )
            ).json()
            assert other["application"] == result["application"]
            assert (await a.get(path)).json() == before

    asyncio.run(run())
