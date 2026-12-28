import asyncio
from uuid import UUID

from sqlalchemy import select

from backend.models import knowledge_maps as maps
from tests.test_identity import api as fixture
from tests.test_quiz import account, client, setup

api = fixture


def test_derivatives(api):
    async def run():
        async with client(api) as a:
            await account(a)
            path, q, _ = await setup(api, a)
            note = path + "/study/notes"
            key = (
                await a.post(
                    note,
                    json=q | {"body": "private text", "concept": "water", "unit": 1},
                )
            ).json()["id"]
            assert key in (await a.post(path + "/graph", json=q)).text
            with api.state.engine.connect() as c:
                payload = c.scalar(
                    select(maps.c.payload).where(maps.c.document == UUID(q["document"]))
                )
                assert (
                    payload
                    and key not in str(payload)
                    and "private text" not in str(payload)
                )
            assert (
                await a.post(note + "/" + key + "/delete/1", json={})
            ).status_code == 200
            assert key not in (await a.post(path + "/graph", json=q)).text

    asyncio.run(run())
