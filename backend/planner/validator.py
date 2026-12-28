"""Check the complete allocation independently of the scheduling search."""

from collections import Counter
from datetime import timedelta


def validate(jobs, capacity, slots, owned, request=None):
    issues = set()
    counts = Counter()
    used = Counter()
    by_id = {j.book: j for j in jobs}
    if len(by_id) != len(jobs) or set(by_id) != owned:
        issues.add("identity")
    if request:
        if {g.book for g in request.books} != owned:
            issues.add("commitments")
        for g in request.books:
            j = by_id.get(g.book)
            if not j or (j.priority, j.offset, j.unit, j.state) != (
                g.priority,
                g.offset,
                g.unit,
                g.state,
            ):
                issues.add("preferences")
                continue
            if (
                g.total is not None
                and g.total != j.total
                or g.pace
                and g.pace != j.pace
                or not g.support
                and (j.assess or j.revise)
            ):
                issues.add("workload")
            if g.state == "active":
                begin = g.begin or request.start
                end = g.deadline or (
                    begin + timedelta(days=g.days - 1)
                    if g.days
                    else request.start + timedelta(days=365)
                )
                if j.first != begin or j.last != end:
                    issues.add("deadline")
        for day, value in capacity.items():
            authorized = (
                request.exceptions.get(
                    day, request.week[day.weekday()] if request.week else 1440
                )
                * 60
            )
            if day < request.start or value < 0 or value > authorized:
                issues.add("calendar")
    seen = set()
    last = {}
    for s in slots:
        j = by_id.get(s.book)
        if not j or j.state != "active":
            issues.add("unauthorized")
            continue
        if s.day not in capacity or not j.first <= s.day <= j.last:
            issues.add("window")
        if (s.day, s.book) in seen or s.book in last and s.day <= last[s.book]:
            issues.add("sequence")
        seen.add((s.day, s.book))
        last[s.book] = s.day
        n = s.high - s.low + 1
        if n <= 0 or s.low != j.offset + counts[s.book] + 1 or s.high > j.total:
            issues.add("range")
        if (s.reading, s.assessment, s.revision) != (
            n * j.read,
            n * j.assess,
            n * j.revise,
        ) or min(s.reading, s.assessment, s.revision) < 0:
            issues.add("duration")
        counts[s.book] += n
        used[s.day] += s.seconds
    for j in jobs:
        if counts[j.book] != j.remaining:
            issues.add("conservation")
        if (
            not j.source
            or not j.pace_source
            or not j.basis
            or not j.title
            or j.total <= 0
            or not 0 <= j.offset <= j.total
            or j.read * j.pace < 3600
        ):
            issues.add("provenance")
    if any(v > capacity.get(k, 0) for k, v in used.items()):
        issues.add("capacity")
    return sorted(issues)
