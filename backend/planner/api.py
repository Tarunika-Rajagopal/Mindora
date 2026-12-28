import hmac
import secrets
import time
from datetime import datetime
from threading import BoundedSemaphore
from uuid import UUID, uuid4

from fastapi import APIRouter
from pydantic import BaseModel, Field
from sqlalchemy import func, select

from backend.contracts import Rejection
from backend.insights.api import context
from backend.insights.core import digest
from backend.models import documents, plan_books, plans, reading_events
from backend.routes import DB, Principal

from .domain import DEFAULTS, Input, RequestPlan, estimate
from .engine import Result, plan

router = APIRouter(prefix="/api/v1/plans", tags=["Reading planner"])
SECRET = secrets.token_bytes(32)
LIMIT = BoundedSemaphore(2)


class Preview(BaseModel):
    result: Result
    signature: str | None = None
    expires: int | None = None


class Confirm(Input):
    inputs: RequestPlan
    signature: str = Field(pattern="^[0-9a-f]{64}$")
    expires: int = Field(strict=True, gt=0, le=9999999999)


class Version(BaseModel):
    id: UUID
    sequence: int
    created: datetime
    inputs: RequestPlan
    result: Result


def latest(db, owner):
    return db.execute(
        select(plans)
        .where(plans.c.owner == owner)
        .order_by(plans.c.sequence.desc())
        .limit(1)
    ).first()


@router.get("")
def history(user: Principal, db: DB) -> list[Version]:
    return older(2147483647, user, db)


@router.get("/older/{before}")
def older(before: int, user: Principal, db: DB) -> list[Version]:
    q = select(plans).where(plans.c.owner == user[0].id)
    if before is not None:
        q = q.where(plans.c.sequence < before)
    return [
        Version.model_validate(r, from_attributes=True)
        for r in db.execute(q.order_by(plans.c.sequence.desc()).limit(3))
    ]


@router.get("/{version}")
def detail(version: UUID, user: Principal, db: DB) -> Version:
    row = db.execute(
        select(plans).where(plans.c.id == version, plans.c.owner == user[0].id)
    ).first()
    if not row:
        raise Rejection(404, "missing", "Plan not found.")
    return Version.model_validate(row, from_attributes=True)


def conflict(message):
    raise Rejection(409, "stale", message)


def check_revision(data, old):
    if data.start < data.local_today():
        raise Rejection(422, "past", "Choose today or a later start in this timezone.")
    if data.previous != (old.id if old else None):
        conflict("Plan changed. Reload and preview again.")
    if not old:
        return
    previous = RequestPlan.model_validate(old.inputs)
    if previous.timezone != data.timezone:
        conflict("Use your existing plan timezone.")
    if not data.baseline:
        conflict(
            "Confirm the current positions and available time. Scheduled reading is not progress."
        )
    selected = {g.book for g in data.books}
    if any(
        g.book not in selected and g.state in ("active", "paused")
        for g in previous.books
    ):
        conflict("Include existing commitments. Pause or discontinue them explicitly.")
    if data.reason == "Initial plan":
        conflict("Provide a revision reason.")


def extent(db, owner, b, g, notes):
    if g.unit == "page":
        if b.pages and g.total and b.pages != g.total:
            notes.append(
                f"Reader extent replaces catalog value {b.pages} for this plan only."
            )
        return g.total or b.pages, (
            "Reader boundary" if g.total else b.origin + " metadata, verify edition"
        )
    d = documents.c
    row = db.execute(
        select(d.kind, d.version, d.checksum, d.state, d.report).where(
            d.owner == owner, d.book == b.id, d.id == g.document
        )
    ).first()
    if not row:
        raise Rejection(404, "missing", "Source not found for this book.")
    report = row.report or {}
    units = report.get("units", [])
    if (
        row.kind != g.unit
        or row.state not in ("complete", "review")
        or row.version != report.get("version")
        or row.checksum != report.get("source_sha256")
        or not units
        or len(units) != report.get("expected")
    ):
        return None, "Unverified source"
    for i, u in enumerate(units):
        ref = (
            f"pdf:{i + 1}"
            if g.unit == "pdf"
            else report.get("metadata", {})
            .get("manifest", {})
            .get(u.get("chapter"), {})
            .get("path")
        )
        if not ref or u.get("index") != i or u.get("location") != ref:
            return None, "Missing location"
    if g.total and g.total > len(units):
        raise Rejection(422, "extent", "Boundary exceeds uploaded source.")
    notes.append(
        "Uploaded extent only. Includes front matter. Source order does not verify printed numbering or text accuracy."
    )
    return g.total or len(units), f"{g.unit} {g.document} v{row.version} {row.checksum}"


def compute(db, owner, data):
    old = latest(db, owner)
    check_revision(data, old)
    jobs = []
    missing = []
    owned = set()
    for g in data.books:
        b, _, _, saved, key = context(db, owner, g.book, False)
        owned.add(b.id)
        notes = []
        genre = "Unknown"
        basis = "Neutral estimate"
        if saved:
            override = saved.settings.get("override")
            if override or saved.fingerprint == key:
                genre = override or saved.result["chosen"]
                basis = "Stage 5 override v1" if override else "Stage 5 suggestion v1"
            else:
                notes.append("Stale suggestion excluded. Refresh your book guidance.")
        if genre not in DEFAULTS:
            raise Rejection(422, "genre", "Refresh genre settings.")
        total, source = extent(db, owner, b, g, notes)
        if not total:
            missing.append(
                f"{b.title} — supply a page count or select a verified source."
            )
            continue
        if g.offset > total or g.state == "completed" and g.offset != total:
            raise Rejection(
                422, "position", "Check confirmed position against the selected extent."
            )
        try:
            jobs.append(
                estimate(
                    g,
                    data.start,
                    total,
                    b.title,
                    genre,
                    basis,
                    source,
                    b.details.get("edition") or b.isbn,
                    notes,
                )
            )
        except ValueError:
            missing.append(f"{b.title} — supply a compatible pace for this source.")
    if missing:
        return Result(
            status="insufficient", jobs=jobs, capacity={}, issues=missing
        ), old
    return plan(data, jobs, owned), old


def signature(owner, data, result, expires, db):
    evidence = list(
        db.scalars(
            select(reading_events.c.id)
            .where(
                reading_events.c.owner == owner,
                reading_events.c.book.in_([g.book for g in data.books]),
            )
            .order_by(reading_events.c.id)
        )
    )
    content = digest(
        [
            owner,
            data.model_dump(mode="json"),
            result.model_dump(mode="json"),
            expires,
            evidence,
        ]
    )
    return hmac.digest(SECRET, content.encode(), "sha256").hex()


def calculate(db, owner, data):
    if not LIMIT.acquire(False):
        raise Rejection(429, "busy", "Planner busy. Try again.")
    try:
        return compute(db, owner, data)
    finally:
        LIMIT.release()


@router.post("/preview")
def preview(data: RequestPlan, user: Principal, db: DB) -> Preview:
    owner = user[0].id
    result, _ = calculate(db, owner, data)
    if result.status != "feasible":
        return Preview(result=result)
    expires = int(time.time()) + 600
    return Preview(
        result=result,
        expires=expires,
        signature=signature(owner, data, result, expires, db),
    )


@router.post("/confirm", status_code=201)
def confirm(data: Confirm, user: Principal, db: DB) -> Version:
    owner = user[0].id
    db.execute(select(func.pg_advisory_xact_lock(owner.int % (2**63))))
    result, old = calculate(db, owner, data.inputs)
    if (
        data.expires <= time.time()
        or result.status != "feasible"
        or not result.validated
        or not hmac.compare_digest(
            data.signature, signature(owner, data.inputs, result, data.expires, db)
        )
    ):
        conflict("Expired or changed plan. Preview it again.")
    version = uuid4()
    row = db.execute(
        plans.insert()
        .values(
            id=version,
            owner=owner,
            sequence=old.sequence + 1 if old else 1,
            previous=data.inputs.previous,
            start=data.inputs.start,
            inputs=data.inputs.model_dump(mode="json"),
            result=result.model_dump(mode="json"),
        )
        .returning(plans)
    ).one()
    db.execute(
        plan_books.insert(),
        [
            {
                "version": version,
                "owner": owner,
                "book": j.book,
                "first": j.first,
                "last": j.last,
                "remaining": j.remaining,
                "seconds": j.cost,
            }
            for j in result.jobs
        ],
    )
    return Version.model_validate(row, from_attributes=True)


@router.get("/sources/{book}")
def sources(book: UUID, user: Principal, db: DB) -> dict:
    owner = user[0].id
    b, _, _, saved, key = context(db, owner, book, False)
    genre = "Unknown"
    if saved:
        genre = saved.settings.get("override") or (
            saved.result["chosen"] if saved.fingerprint == key else "Unknown"
        )
    d = documents.c
    rows = db.execute(
        select(
            d.id, d.kind, d.name, d.report["expected"].as_integer().label("count")
        ).where(
            d.owner == owner,
            d.book == b.id,
            d.kind.in_(["pdf", "epub"]),
            d.state.in_(["complete", "review"]),
        )
    )
    return {
        "genre": genre,
        "rate": DEFAULTS[genre][0],
        "files": [dict(r._mapping) for r in rows],
    }
