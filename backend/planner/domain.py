import re
from datetime import date, datetime, timedelta
from typing import Annotated, Literal
from uuid import UUID
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from backend.insights.core import POLICIES

HORIZON = 366
Minutes = Annotated[int, Field(strict=True, ge=0, le=1440)]
# Units per hour and separate seconds per unit for assessment and revision.
DEFAULTS = {
    "Fiction": (40, 3, 5),
    "Fantasy": (35, 4, 6),
    "Science fiction": (32, 5, 8),
    "Technical": (12, 30, 45),
    "Academic": (15, 24, 36),
    "Science": (18, 20, 30),
    "Self-improvement": (28, 10, 15),
    "History": (25, 8, 15),
    "Biography": (30, 6, 12),
    "Other": (24, 6, 10),
    "Non-fiction": (24, 8, 12),
    "Unknown": (24, 6, 10),
}
assert DEFAULTS.keys() == POLICIES.keys()


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Goal(Input):
    book: UUID
    state: Literal["active", "paused", "completed", "discontinued"] = "active"
    document: UUID | None = None
    unit: Literal["page", "pdf", "epub"] = "page"
    total: int | None = Field(None, strict=True, ge=1, le=100000)
    offset: int = Field(0, strict=True, ge=0, le=100000)
    pace: int | None = Field(None, strict=True, ge=1, le=240)
    observed_units: int | None = Field(None, strict=True, ge=1, le=10000)
    observed_minutes: int | None = Field(None, strict=True, ge=1, le=10080)
    priority: int = Field(2, strict=True, ge=1, le=3)
    support: bool = Field(True, strict=True)
    days: int | None = Field(None, strict=True, ge=1, le=HORIZON)
    deadline: date | None = None
    begin: date | None = None

    @field_validator("begin", "deadline", mode="before")
    @classmethod
    def dates(cls, v):
        if (
            v is not None
            and type(v) is not date
            and (
                not isinstance(v, str)
                or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", v)
            )
        ):
            raise ValueError("Use calendar dates")
        return v

    @model_validator(mode="after")
    def valid(self):
        if (self.unit == "page") != (self.document is None):
            raise ValueError("Check source")
        if self.total and self.offset > self.total:
            raise ValueError("Position beyond extent")
        if self.days and self.deadline:
            raise ValueError("Use duration or deadline")
        if bool(self.observed_units) != bool(self.observed_minutes):
            raise ValueError("Supply both observation fields")
        if (
            self.observed_units
            and not self.observed_minutes
            <= self.observed_units * 60
            <= 240 * self.observed_minutes
        ):
            raise ValueError("Invalid observed rate")
        return self


class RequestPlan(Input):
    start: date
    timezone: str = Field(min_length=1, max_length=64)
    week: list[Minutes] | None = Field(None, min_length=7, max_length=7)
    exceptions: dict[date, Minutes] = Field(default_factory=dict, max_length=40)
    books: list[Goal] = Field(min_length=1, max_length=8)
    previous: UUID | None = None
    reason: str = Field("Initial plan", min_length=1, max_length=140)
    baseline: bool = Field(False, strict=True)

    @field_validator("start", mode="before")
    @classmethod
    def date_input(cls, v):
        return Goal.dates(v)

    @model_validator(mode="after")
    def valid(self):
        if any(ord(c) < 32 for c in self.reason):
            raise ValueError("Invalid reason")
        try:
            ZoneInfo(self.timezone)
        except (ZoneInfoNotFoundError, ValueError) as exc:
            raise ValueError("Unknown timezone") from exc
        end = (
            self.start + timedelta(days=HORIZON - 1)
            if self.start.year < 9999
            else self.start
        )
        if self.start.year >= 9999 or len({b.book for b in self.books}) != len(
            self.books
        ):
            raise ValueError("Invalid date or duplicate")
        if any(not self.start <= d <= end for d in self.exceptions):
            raise ValueError("Outside horizon")
        for b in self.books:
            begin = b.begin or self.start
            if b.state != "active":
                continue
            if (
                not self.start <= begin <= end
                or b.deadline
                and not begin <= b.deadline <= end
                or b.days
                and (begin - self.start).days + b.days > HORIZON
            ):
                raise ValueError("Invalid date range")
            if not (self.week or b.days or b.deadline):
                raise ValueError("Provide capacity or target")
        return self

    def local_today(self):
        return datetime.now(ZoneInfo(self.timezone)).date()


class Job(Input):
    book: UUID
    title: str
    genre: str
    basis: str
    source: str
    edition: str | None
    unit: str
    total: int
    offset: int
    first: date
    last: date
    priority: int
    state: str
    pace: int
    pace_source: str
    read: int
    assess: int
    revise: int
    notes: list[str]

    @property
    def cost(self):
        return self.read + self.assess + self.revise

    @property
    def remaining(self):
        return self.total - self.offset if self.state == "active" else 0


def estimate(
    goal,
    start,
    total,
    title,
    genre="Unknown",
    basis="Neutral",
    source="Reader",
    edition=None,
    notes=(),
):
    rate, a, r = DEFAULTS[genre]
    pace = goal.pace or (
        goal.observed_units * 60 // goal.observed_minutes
        if goal.observed_units
        else None
    )
    provenance = (
        "Reader estimate"
        if goal.pace
        else "Reader-reported sample, rounded down"
        if pace
        else "Provisional genre estimate"
    )
    if goal.unit == "epub":
        if not pace:
            raise ValueError("Confirm an EPUB sections/hour estimate")
        notes = (
            *notes,
            "Sections vary in length. Equal time per section is an approximation.",
        )
    pace = pace or rate
    first = (goal.begin or start) if goal.state == "active" else start
    last = goal.deadline or (
        first + timedelta(days=goal.days - 1)
        if goal.days and goal.state == "active"
        else start + timedelta(days=HORIZON - 1)
    )
    return Job(
        book=goal.book,
        title=title,
        genre=genre,
        basis=basis,
        source=source,
        edition=edition,
        unit=goal.unit,
        total=total,
        offset=goal.offset,
        first=first,
        last=last if goal.state == "active" else start,
        priority=goal.priority,
        state=goal.state,
        pace=pace,
        pace_source=provenance,
        read=(3600 + pace - 1) // pace,
        assess=a if goal.support else 0,
        revise=r if goal.support else 0,
        notes=list(notes),
    )


class Slot(Input):
    book: UUID
    day: date
    low: int
    high: int
    reading: int
    assessment: int
    revision: int

    @property
    def seconds(self):
        return self.reading + self.assessment + self.revision
