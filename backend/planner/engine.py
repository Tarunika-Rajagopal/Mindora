from datetime import date, timedelta
from typing import Literal

from pydantic import BaseModel

from .domain import HORIZON, Job, Slot
from .validator import validate


class Result(BaseModel):
    status: Literal[
        "feasible", "infeasible", "unresolved", "suggestion", "insufficient"
    ]
    jobs: list[Job]
    capacity: dict[date, int]
    slots: list[Slot] = []
    issues: list[str] = []
    alternatives: list[str] = []
    summaries: list[dict] = []
    version: str = "edf-1"
    validated: bool = False


def allocate(jobs, calendar, peak=86400):
    left = {j.book: j.remaining for j in jobs}
    slots = []
    for day, seconds in calendar.items():
        available = min(peak, seconds)
        for j in jobs:
            if not left[j.book] or day < j.first:
                continue
            if day > j.last:
                return None
            n = min(left[j.book], available // j.cost)
            if not n:
                continue
            first = j.total - left[j.book] + 1
            slots.append(
                Slot(
                    book=j.book,
                    day=day,
                    low=first,
                    high=first + n - 1,
                    reading=n * j.read,
                    assessment=n * j.assess,
                    revision=n * j.revise,
                )
            )
            available -= n * j.cost
            left[j.book] -= n
    return None if any(left.values()) else slots


def small_search(jobs, cap, budget=5000):
    """Enumerate nondecreasing date indices per book. None means no proof."""
    days = list(cap)
    units = (
        [(j, k) for j in jobs for k in range(j.offset + 1, j.total + 1) if j.remaining]
        if sum(j.remaining for j in jobs) <= 18 and len(cap) <= 14
        else None
    )
    if units is None:
        return None
    left = list(cap.values())
    placed = []

    def search(i):
        nonlocal budget
        if i == len(units):
            return True
        budget -= 1
        if budget < 0:
            return None
        job, k = units[i]
        for pos in range(placed[-1] if k > job.offset + 1 else 0, len(days)):
            if not job.first <= days[pos] <= job.last or left[pos] < job.cost:
                continue
            left[pos] -= job.cost
            placed.append(pos)
            result = search(i + 1)
            if result is not False:
                return result
            placed.pop()
            left[pos] += job.cost
        return False

    found = search(0)
    if not found:
        return found
    rows = []
    for i, day in enumerate(days):
        for j in jobs:
            ks = [
                k
                for (job, k), pos in zip(units, placed)
                if job.book == j.book and pos == i
            ]
            if ks:
                rows.append(
                    Slot(
                        book=j.book,
                        day=day,
                        low=ks[0],
                        high=ks[-1],
                        reading=len(ks) * j.read,
                        assessment=len(ks) * j.assess,
                        revision=len(ks) * j.revise,
                    )
                )
    return rows


def proofs(jobs, cap):
    reasons = []
    for j in jobs:
        window = [v for d, v in cap.items() if j.first <= d <= j.last]
        if j.remaining > sum(v // j.cost for v in window):
            reasons.append(
                f"unit_window · {j.title} needs {j.remaining} units, room for {sum(v // j.cost for v in window)}"
            )
    for start in sorted({j.first for j in jobs}):
        for end in sorted({j.last for j in jobs}):
            need = sum(
                j.cost * j.remaining for j in jobs if j.first >= start and j.last <= end
            )
            spare = sum(v for d, v in cap.items() if start <= d <= end)
            if need > spare:
                reasons.append(
                    f"deadline_window · {start} to {end} short by {need - spare} seconds"
                )
    return reasons


def verified(jobs, cap, owned):
    slots = allocate(jobs, cap)
    return slots is not None and not validate(jobs, cap, slots, owned)


def alternatives(jobs, cap, extended, owned):
    options = []

    def extra(m):
        return {d: min(86400, v + 60 * m) if v else 0 for d, v in cap.items()}

    low, high = 0, 1440
    if verified(jobs, extra(high), owned):
        while high - low > 1:
            m = (high + low) // 2
            if verified(jobs, extra(m), owned):
                high = m
            else:
                low = m
        options.append(f"Add {high} min on each available date (up to 1440 min).")
    longer = [
        j.model_copy(update={"last": max(extended)}) if j.remaining else j for j in jobs
    ]
    proposed = allocate(longer, extended)
    if proposed and not validate(longer, extended, proposed, owned):
        until = max(max(s.day for s in proposed), max(cap))
        if until > max(cap):
            options.append(f"Extend active deadlines together through {until}.")
    for j in jobs:
        if j.remaining and len([k for k in jobs if k.remaining]) > 1:
            kept = [k for k in jobs if k.book != j.book]
            if verified(kept, cap, owned - {j.book}):
                options.append(f"Pause {j.title} and keep the other deadlines.")
    if not options:
        options.append(
            "No verified adjustment within these limits. Review unavailable dates and workload."
        )
    return options


def plan(req, jobs, owned):
    jobs = sorted(jobs, key=lambda j: (j.last, -j.priority, str(j.book)))
    active = [j for j in jobs if j.remaining]
    end = max((j.last for j in active), default=req.start)
    all_days = [req.start + timedelta(days=i) for i in range(HORIZON)]
    full = {
        d: 60 * req.exceptions.get(d, req.week[d.weekday()] if req.week else 1440)
        for d in all_days
    }
    cap = {d: v for d, v in full.items() if d <= end}
    summaries = []
    for j in jobs:
        eligible = sum(1 for d, v in cap.items() if v and j.first <= d <= j.last)

        def avg(seconds, count=eligible):
            return (seconds + count * 60 - 1) // (count * 60) if count else None

        summaries.append(
            {
                "book": str(j.book),
                "eligible": eligible,
                "units": j.remaining,
                "reading": j.remaining * j.read,
                "assessment": j.remaining * j.assess,
                "revision": j.remaining * j.revise,
                "daily_read": avg(j.remaining * j.read),
                "daily_total": avg(j.remaining * j.cost),
            }
        )
    result = Result(status="unresolved", jobs=jobs, capacity=cap, summaries=summaries)
    reasons = proofs(active, cap)
    slots = None if reasons else allocate(jobs, cap)
    if not reasons and slots is None:
        witness = small_search(jobs, cap)
        if witness is False:
            reasons.append(
                "packing · Exhausted every ordered assignment within these windows."
            )
        elif witness is not None:
            slots = witness
    if slots is None:
        result.status = "infeasible" if reasons else "unresolved"
        result.issues = reasons or [
            "packing · No fit found by deadline-first search. Impossibility unproven."
        ]
        result.alternatives = alternatives(jobs, cap, full, owned)
        return result
    # Retain a feasible witness even if packing is not monotonic in peak capacity.
    if active and all(g.days or g.deadline for g in req.books if g.state == "active"):
        lo, hi = 0, max(cap.values()) // 60
        while hi - lo > 1:
            m = (lo + hi) // 2
            candidate = allocate(jobs, cap, 60 * m)
            if candidate is not None:
                hi, slots = m, candidate
            else:
                lo = m
        if req.week is None:
            cap = {d: min(v, hi * 60) for d, v in cap.items()}
            result.capacity = cap
            result.alternatives = [
                f"Try {hi} minutes per day and preview again with availability."
            ]
    result.issues = validate(jobs, cap, slots, owned, req)
    if not result.issues:
        result.status = "feasible" if req.week else "suggestion"
        result.validated = True
        result.slots = slots
    return result
