"""Exhaustive two-day packing oracle independent of the EDF code."""

from collections import Counter
from datetime import date, timedelta
from itertools import product
from statistics import median
from time import perf_counter
from uuid import UUID

from backend.planner.domain import Goal, RequestPlan, estimate
from backend.planner.engine import plan

DAY = date(2028, 2, 28)


def fixture(counts, costs, capacity, windows):
    goals = [
        Goal(
            book=UUID(int=i + 1),
            total=n,
            pace=60 // costs[i],
            support=False,
            days=windows[i],
        )
        for i, n in enumerate(counts)
    ]
    req = RequestPlan(
        books=goals,
        start=DAY,
        timezone="UTC",
        week=[*capacity, *([0] * (7 - len(capacity)))],
    )
    jobs = [estimate(g, DAY, g.total, str(i)) for i, g in enumerate(goals)]
    return req, jobs, {j.book for j in jobs}


def oracle(counts, costs, caps, windows):
    # Each variable counts the units assigned to the first day.
    for x, y in product(range(counts[0] + 1), range(counts[1] + 1)):
        if windows[0] == 1 and x != counts[0] or windows[1] == 1 and y != counts[1]:
            continue
        if (
            x * costs[0] + y * costs[1] <= caps[0]
            and (counts[0] - x) * costs[0] + (counts[1] - y) * costs[1] <= caps[1]
        ):
            return True
    return False


def evaluate():
    tally = Counter()
    times = []
    slots = switches = 0
    for a, b, c, d, m, n, w in product(
        (1, 2), (1, 2), (1, 2, 3), (1, 2, 3), range(5), range(5), (1, 2)
    ):
        args = ((a, b), (c, d), (m, n), (w, 2))
        expected = oracle(*args)
        data = fixture(*args)
        start = perf_counter()
        r = plan(*data)
        times.append(1000 * (perf_counter() - start))
        assert r == plan(*data)
        tally[expected, r.status] += 1
        if r.status == "infeasible":
            assert not expected
        if r.status != "feasible":
            continue
        assert expected and r.validated
        used = Counter()
        seen = set()
        for s in r.slots:
            i = s.book.int - 1
            assert DAY <= s.day <= DAY + timedelta(days=(w if not i else 2) - 1)
            assert type(s.low) is type(s.high) is int
            for k in range(s.low, s.high + 1):
                assert (i, k) not in seen
                seen.add((i, k))
                used[s.day] += (c, d)[i]
        assert seen == {
            (i, k + 1) for i, size in enumerate((a, b)) for k in range(size)
        }
        assert used[DAY] <= m and used[DAY + timedelta(days=1)] <= n
        slots += len(r.slots)
        switches += len(r.slots) - len(used)
    print(
        "cases",
        len(times),
        tally,
        "slots",
        slots,
        "same-day switches",
        switches,
        "median and max ms",
        round(median(times), 4),
        round(max(times), 3),
    )
    req, jobs, ids = fixture([250] * 8, [1] * 8, [10] * 7, [366] * 8)
    start = perf_counter()
    result = plan(req, jobs, ids)
    assert result.validated
    print(
        "8 books 366 days",
        len(result.slots),
        "slots",
        round((perf_counter() - start) * 1000, 3),
        "ms",
    )
    return tally


if __name__ == "__main__":
    evaluate()
