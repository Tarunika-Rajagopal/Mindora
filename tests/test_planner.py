import asyncio
from datetime import date, timedelta
from types import SimpleNamespace
from uuid import uuid4

import pytest
from pydantic import ValidationError
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from backend.contracts import Rejection
from backend.planner.api import check_revision, extent
from backend.planner.domain import Goal, RequestPlan, estimate
from backend.planner.engine import allocate, plan, small_search
from backend.planner.validator import validate
from tests.evaluate_planner import DAY, fixture, oracle
from tests.test_identity import api as identity_api
from tests.test_identity import client, details, login, register

api = identity_api


@pytest.mark.parametrize(
    "patch",
    [
        {"pace": 0},
        {"pace": 1.2},
        {"total": 0},
        {"total": -1},
        {"offset": 4},
        {"unit": "chapter"},
        {"days": 367},
        {"days": 0},
        {"deadline": "bad"},
        {"priority": 4},
        {"deadline": 1},
        {"deadline": "2028-03-01", "days": 1},
        {"observed_minutes": 0},
        {"observed_units": 5},
        {"support": "true"},
    ],
)
def test_invalid_goal(patch):
    with pytest.raises(ValidationError):
        Goal(**({"book": uuid4(), "total": 3} | patch))


@pytest.mark.parametrize(
    "patch",
    [
        {"week": [-1] * 7},
        {"week": [1441] * 7},
        {"week": [True] * 7},
        {"week": []},
        {"timezone": "not/a/zone"},
        {"start": "2028-03-02"},
        {"books": []},
        {"books": [{"book": uuid4()} for _ in range(9)]},
    ],
)
def test_invalid_plan(patch):
    with pytest.raises(ValidationError):
        RequestPlan.model_validate(
            {
                "week": [2] * 7,
                "timezone": "UTC",
                "start": DAY,
                "books": [{"book": uuid4(), "deadline": DAY}],
            }
            | patch
        )


def test_deadlines():
    req, jobs, ids = fixture([4], [1], [2, 2], [2])
    r = plan(req, jobs, ids)
    assert r.validated and r.summaries[0]["daily_read"] == 2
    assert [s.day for s in r.slots] == [DAY, date(2028, 2, 29)]
    assert [s.high for s in r.slots] == [2, 4]
    assert plan(req, jobs, ids) == r
    req.week = None
    suggestion = plan(req, jobs, ids)
    assert (
        suggestion.status == "suggestion" and max(suggestion.capacity.values()) == 120
    )
    req.week = [1, 3, 0, 4, 0, 0, 0]
    assert [s.high for s in plan(req, jobs, ids).slots] == [1, 4]
    req.exceptions = {DAY: 0}
    short = plan(req, jobs, ids)
    assert (
        short.status == "infeasible"
        and "60 seconds" in str(short.issues)
        and "Add 1 min" in str(short.alternatives)
    )
    assert "2028-03-02" in str(short.alternatives)
    req.books[0].offset = jobs[0].offset = 4
    assert plan(req, jobs, ids).slots == [] and plan(req, jobs, ids).validated
    req.books[0].offset = jobs[0].offset = 1
    assert plan(req, jobs, ids).slots[0].low == 2


def test_pace():
    g = Goal(book=uuid4(), total=5, offset=2)

    def job(genre):
        return estimate(g, DAY, 5, "T", genre)

    assert job("Unknown").pace == 24
    assert job("Fiction").cost < job("Technical").cost
    assert job("Technical").revise == 45 and job("Technical").assess == 30
    g.observed_minutes = 7
    g.observed_units = 2
    assert job("Fiction").pace == 17
    g.pace = 31
    assert job("Technical").read == 117 and job("Technical").remaining == 3
    assert "Reader estimate" == job("Technical").pace_source
    assert job("Technical").last == DAY + timedelta(days=365)


def test_packing():
    data = fixture([1, 1], [1, 2], [2, 1], [2, 2])
    assert oracle((1, 1), (1, 2), (2, 1), (2, 2))
    assert allocate(data[1], {DAY: 120, DAY + timedelta(days=1): 60}) is None
    assert plan(*data).validated
    assert small_search(data[1], {DAY: 120, DAY + timedelta(days=1): 60}, 0) is None
    assert plan(*fixture([1, 1], [1, 2], [2, 1, 0, 0, 0, 0, 0], [2, 2])).validated
    data[0].books[1].priority = data[1][1].priority = 3
    r = plan(*data)
    assert r.validated and r.slots[0].book == data[1][1].book
    assert len(r.slots) == 2
    assert plan(*fixture([3, 1], [1, 1], [2, 5], [1, 2])).status == "infeasible"
    mixed = plan(*fixture([2, 2], [1, 1], [3, 2], [1, 1]))
    assert "deadline_window" in str(mixed.issues) and "Pause" in str(mixed.alternatives)


def test_validator():
    q, j, ids = fixture([2], [1], [2], [1])
    result = plan(q, j, ids)
    cap = result.capacity
    slot = result.slots[0]
    for patch in [
        {"reading": -1},
        {"book": uuid4()},
        {"low": 0},
        {"high": 3},
        {"assessment": 1},
        {"day": DAY + timedelta(days=1)},
    ]:
        assert validate(j, cap, [slot.model_copy(update=patch)], ids)
    assert validate(j, cap, [], ids)
    assert validate(j, cap, [slot, slot], ids)
    assert validate(j, cap, [slot], set())
    assert validate(j, {DAY: 119}, [slot], ids) == ["capacity"]
    assert validate(j, {DAY: 180}, [slot], ids, q) == ["calendar"]
    q.books[0].priority = 3
    assert validate(j, cap, [slot], ids, q) == ["preferences"]


def test_unresolved():
    req, jobs, ids = fixture([1, 1], [1, 2], [2, 1], [15, 15])
    req.exceptions = {DAY + timedelta(days=i): 0 for i in range(2, 15)}
    assert plan(req, jobs, ids).status == "unresolved"


def test_calendar():
    start = date(2028, 3, 11)
    goal = Goal(
        book=uuid4(),
        total=2,
        pace=60,
        begin=start + timedelta(days=1),
        deadline=start + timedelta(days=2),
        support=False,
    )
    q = RequestPlan(
        books=[goal], week=[1] * 7, timezone="America/New_York", start=start
    )
    assert [
        s.day for s in plan(q, [estimate(goal, start, 2, "A")], {goal.book}).slots
    ] == [goal.begin, goal.deadline]
    goal.begin = None
    goal.deadline = None
    assert plan(q, [estimate(goal, start, 2, "A")], {goal.book}).slots[
        -1
    ].day == start + timedelta(days=1)


def test_sources():
    b = SimpleNamespace(id=uuid4(), pages=200, origin="manual")
    owner = uuid4()
    g = Goal(book=b.id, total=100)
    notes = []
    assert extent(None, owner, b, g, notes)[0] == 100 and notes
    for kind in ("pdf", "epub"):
        g = Goal(book=b.id, unit=kind, document=uuid4(), total=1, pace=3)
        row = SimpleNamespace(
            kind=kind,
            checksum="x",
            version=1,
            state="review",
            report={
                "source_sha256": "x",
                "version": 1,
                "expected": 2,
                "metadata": {
                    "manifest": {"a": {"path": "a.xhtml"}, "b": {"path": "b.xhtml"}}
                },
                "units": [
                    {
                        "index": i,
                        "chapter": key,
                        "location": key + ".xhtml"
                        if kind == "epub"
                        else f"pdf:{i + 1}",
                    }
                    for i, key in enumerate("ab")
                ],
            },
        )
        db = SimpleNamespace(
            execute=lambda _, value=row: SimpleNamespace(first=lambda: value)
        )
        assert extent(db, owner, b, g, [])[0] == 1
        g.total = 3
        with pytest.raises(Rejection):
            extent(db, owner, b, g, [])
        row.report["units"][0]["location"] = "missing"
        assert extent(db, owner, b, g, [])[0] is None


def test_missed():
    old, j, ids = fixture([4], [1], [2, 2], [2])
    snapshot = SimpleNamespace(id=uuid4(), inputs=old.model_dump())
    today = date.today() + timedelta(days=2)
    new = RequestPlan(
        start=today,
        books=[Goal(book=j[0].book, total=4, pace=60, support=False, days=1)],
        timezone="UTC",
        previous=snapshot.id,
        week=[2] * 7,
        reason="Missed date",
    )
    with pytest.raises(Rejection):
        check_revision(new, snapshot)
    new.baseline = True
    check_revision(new, snapshot)
    assert (
        plan(new, [estimate(new.books[0], today, 4, "A")], ids).status == "infeasible"
    )
    assert old.books[0].offset == 0
    old.start = old.local_today() - timedelta(days=1)
    with pytest.raises(Rejection):
        check_revision(old, None)


def test_api(api):
    async def run():
        path = "/api/v1/plans"
        async with client(api) as a, client(api) as b:
            assert (await a.get(path)).status_code == 401
            for c in (a, b):
                creds = details()
                await register(c, creds)
                await login(c, creds)
            base = "/api/v1/library/books"
            ids = [
                (await a.post(base + "/manual", json={"title": t})).json()["id"]
                for t in ["A", "B"]
            ]

            async def preview(data, c=a):
                return await c.post(path + "/preview", json=data)

            async def confirm(data, c=a):
                return await c.post(path + "/confirm", json=data)

            async def signed(data):
                p = (await preview(data)).json()
                assert p["result"]["validated"] and p["signature"]
                return {
                    "inputs": data,
                    "expires": p["expires"],
                    "signature": p["signature"],
                }

            g = {"book": ids[0], "days": 2}
            req = {
                "start": str(date.today() + timedelta(days=2)),
                "timezone": "Asia/Kolkata",
                "week": [30] * 7,
                "books": [g],
            }
            assert (await preview(req, b)).status_code == 404
            assert (await preview(req | {"owner": "x"})).status_code == 422
            assert (await preview(req | {"books": [g, g]})).status_code == 422
            assert (await preview(req)).json()["result"]["status"] == "insufficient"
            g["total"] = 6
            pending = await signed(req)
            assert (await confirm(pending, b)).status_code == 404
            assert (await confirm(pending | {"expires": 1})).status_code == 409
            assert (await confirm(pending | {"slots": []})).status_code == 422
            assert (
                await confirm(pending | {"inputs": req | {"week": [31] * 7}})
            ).status_code == 409
            await a.post(
                base + "/" + ids[0] + "/insights", json={"override": "Technical"}
            )
            assert (await confirm(pending)).status_code == 409
            pending = await signed(req)
            assert (await a.get(path)).json() == []
            results = await asyncio.gather(confirm(pending), confirm(pending))
            assert sorted(r.status_code for r in results) == [201, 409]
            v = next(r.json() for r in results if r.status_code == 201)
            assert v["result"]["jobs"][0]["genre"] == "Technical"
            assert (await b.get(path + "/" + v["id"])).status_code == 404
            assert (await b.get(path)).json() == []
            other = {"book": ids[1], "days": 3, "total": 10, "priority": 3, "pace": 60}
            revision = req | {
                "previous": v["id"],
                "reason": "Add book",
                "baseline": True,
                "books": [g, other],
            }
            assert (await preview(revision, b)).status_code == 409
            assert (await preview(revision | {"books": [other]})).status_code == 409
            assert (await preview(revision | {"week": [1] * 7})).json()["result"][
                "status"
            ] == "infeasible"
            assert (await a.get(path)).json() == [v]
            for i, state in enumerate(
                ["active", "paused", "active", "completed", "discontinued"], 2
            ):
                other.update(
                    state=state,
                    offset=10 if state == "completed" else 2,
                    days=4,
                    priority=1,
                )
                res = await confirm(await signed(revision))
                assert res.status_code == 201
                current = res.json()
                assert current["sequence"] == i
                assert any(s["book"] == ids[1] for s in current["result"]["slots"]) == (
                    state == "active"
                )
                revision["previous"] = current["id"]
            assert (await a.get(path + "/older/4")).json()[-1] == v
            assert (await b.get(path + "/older/4")).json() == []
            with pytest.raises(IntegrityError), api.state.engine.begin() as c:
                c.execute(
                    text(
                        "insert into plan_versions select :new,owner,sequence+1,id,start,created,inputs,result from plan_versions where id=:id"
                    ),
                    {"new": uuid4(), "id": revision["previous"]},
                )
                c.execute(
                    text(
                        "insert into plan_books (owner,version,book,first,last,remaining,seconds) values (:o,:v,:b,current_date,current_date,1,1)"
                    ),
                    {"o": uuid4(), "v": v["id"], "b": uuid4()},
                )
            assert (await a.get(path)).json()[0]["sequence"] == 6
            with api.state.engine.begin() as c:
                assert not c.scalar(
                    text(
                        "select has_table_privilege('plan_versions','UPDATE,DELETE,TRUNCATE')"
                    )
                )
                assert not c.scalar(
                    text(
                        "select has_table_privilege('plan_books','UPDATE,DELETE,TRUNCATE')"
                    )
                )

    asyncio.run(run())
