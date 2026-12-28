import asyncio
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from uuid import uuid4

import pytest
from fsrs import Card, Rating, Scheduler
from sqlalchemy import text

from backend.memory import budget, queue, replay
from tests.test_identity import api as fixture
from tests.test_quiz import account, client, setup

api = fixture
NOW = datetime(2026, 1, 1, tzinfo=UTC)


def event(rating, at):
    return SimpleNamespace(
        at=at,
        term="water",
        stamp="a" * 64,
        id=uuid4(),
        evidence={"rating": rating, "undo": None},
    )


@pytest.mark.parametrize(("r", "seconds"), [(1, 60), (2, 330), (3, 600), (4, 691200)])
def test_reference(r, seconds):
    x = replay([event(r, NOW)], NOW)
    assert x["due"] == NOW + timedelta(seconds=seconds)
    assert replay([], NOW)["estimate"] is None


def test_replay():
    s = Scheduler(enable_fuzzing=False)
    c = Card(card_id=7, due=NOW)
    events = []
    for day, rating in [(0, 1), (1, 1), (2, 2), (6, 3), (365, 4)]:
        at = NOW + timedelta(days=day)
        events.append(event(rating, at))
        c, _ = s.review_card(c, Rating(rating), at)
        assert replay(events, at)["due"] == c.due
    assert replay(events, at)["failures"] == 2
    assert replay(events, at + timedelta(days=365))["estimate"] < 1


def test_time():
    plan = SimpleNamespace(
        inputs={"timezone": "America/New_York"},
        result={
            "capacity": {"2025-12-31": 240},
            "slots": [
                {"day": "2025-12-31", "assessment": 0, "reading": 60, "revision": 60}
            ],
        },
    )
    assert budget(plan, NOW, 10) == 2
    assert queue(
        [
            {"term": "a", "priority": 1, "due": None},
            {"term": "b", "priority": 3, "due": NOW},
        ],
        2,
        NOW,
    ) == ["b"]


def test_memory(api):
    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            path, q, _ = await setup(api, a)
            other, o, _ = await setup(api, a, "Clouds")
            url = path + "/memory"
            assert (await b.post(url, json=q)).status_code == 404
            data = q | {"id": str(uuid4()), "revision": 0, "term": "water", "rating": 3}
            assert (await b.post(url + "/rate", json=data)).status_code == 404
            for _ in range(2):
                result = (await a.post(url + "/rate", json=data)).json()
                assert result["cards"][0]["reviews"] == 1
            assert (
                await a.post(url + "/rate", json=data | {"rating": 1})
            ).status_code == 409
            assert (await a.post(other + "/memory", json=o)).json()["cards"][0][
                "estimate"
            ] is None
            undo = q | {
                "id": str(uuid4()),
                "term": "water",
                "revision": 1,
                "undo": data["id"],
            }
            assert (await a.post(url + "/rate", json=undo)).json()["cards"][0][
                "estimate"
            ] is None
            with api.state.engine.connect() as conn:
                assert not conn.scalar(
                    text("select has_table_privilege('review_events','DELETE,UPDATE')")
                )

    asyncio.run(run())
