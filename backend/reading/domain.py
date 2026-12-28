"""Validated claims, versioned location updates and interval arithmetic."""

from datetime import UTC, date, datetime, timedelta
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator

from backend.contracts import Rejection

Unit = Annotated[int, Field(ge=1, le=100000, strict=True)]
Stamp = Annotated[str, Field(pattern="^[a-f0-9]{64}$")]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Move(Input):
    stamp: Stamp
    revision: int = Field(ge=0, le=2147483646, strict=True)
    unit: Unit
    block: int = Field(ge=0, le=100000, strict=True, default=0)


class Claim(Input):
    id: UUID
    edition: Stamp
    confirmed: bool = Field(strict=True)
    document: UUID | None = None
    stamp: Stamp | None = None
    first: Unit
    last: Unit
    printed: Unit | None = None
    day: date
    minutes: int | None = Field(None, ge=1, le=720, strict=True)
    active: int | None = Field(None, ge=1, le=1800, strict=True)

    @model_validator(mode="after")
    def check(self):
        if (
            not self.confirmed
            or self.last < self.first
            or self.day > datetime.now(UTC).date() + timedelta(days=1)
            or self.day.year < 1900
        ):
            raise ValueError
        if self.document:
            if (
                not self.stamp
                or self.minutes is not None
                or self.active
                and self.first != self.last
            ):
                raise ValueError
        elif self.stamp or self.printed or self.active:
            raise ValueError
        return self


class Undo(Input):
    id: UUID
    undo: UUID
    edition: Stamp
    confirmed: bool = Field(strict=True)


def validate_claim(data, edition, total, resource, existing):
    if data.edition != edition:
        raise Rejection(409, "edition", "Edition changed. Reopen this book.")
    if not data.document:
        if total and data.last > total:
            raise Rejection(422, "range", "Outside this edition.")
        return "physical"
    if not resource or resource["stamp"] != data.stamp:
        raise Rejection(409, "resource", "Source changed. Reopen the document.")
    if data.last > resource["count"]:
        raise Rejection(422, "range", "Outside this document.")
    if data.printed:
        if (
            resource["kind"] != "pdf"
            or total
            and data.printed + data.last - data.first > total
        ):
            raise Rejection(422, "mapping", "Invalid printed range.")
        for row in existing:
            p = row.payload
            if (
                row.document != data.document
                or row.stamp != data.stamp
                or not p.get("printed")
            ):
                continue
            a = p["printed"]
            if (
                max(row.first, data.first) <= min(row.last, data.last)
                or max(a, data.printed)
                <= min(a + row.last - row.first, data.printed + data.last - data.first)
            ) and a - row.first != data.printed - data.first:
                raise Rejection(
                    409,
                    "mapping",
                    "Conflicting mapping. Withdraw the incorrect claim first.",
                )
    return resource["kind"]


def coverage(ranges, total):
    merged = []
    for start, end in sorted(ranges):
        if merged and start <= merged[-1][1] + 1:
            merged[-1][1] = max(end, merged[-1][1])
        else:
            merged.append([start, end])
    count = sum(b - a + 1 for a, b in merged)
    unread = []
    cursor = 1
    for a, b in merged:
        if a > cursor:
            unread.append([cursor, a - 1])
        cursor = b + 1
    if total and cursor <= total:
        unread.append([cursor, total])
    return {
        "ranges": merged,
        "unique": count,
        "continuous": merged[0][1] if merged and merged[0][0] == 1 else 0,
        "total": total,
        "remaining": total - count if total else None,
        "unread": unread,
        "percent": (10000 * count // total) / 100 if total else None,
    }


def effective(rows):
    removed = {r.undo for r in rows if r.undo}
    return [r for r in rows if not r.undo and r.id not in removed]


def aggregate(rows, total, doc=None, stamp=None):
    ranges = []
    for r in rows:
        if doc is not None:
            if r.document == doc and r.stamp == stamp:
                ranges.append((r.first, r.last))
        elif not r.document:
            ranges.append((r.first, r.last))
        elif r.payload.get("printed"):
            start = r.payload["printed"]
            ranges.append((start, start + r.last - r.first))
    if total:
        ranges = [(a, min(b, total)) for a, b in ranges if a <= total]
    return coverage(ranges, total)


def pace(row):
    p = row.payload
    seconds = p.get("active") or (p.get("minutes") or 0) * 60
    n = row.last - row.first + 1
    if seconds < 60 or not seconds <= 3600 * n <= 240 * seconds:
        return None
    return {
        "units": n,
        "seconds": seconds,
        "per_hour": 3600 * n // seconds,
        "source": "visible interaction estimate"
        if row.document
        else "self-reported physical",
    }
