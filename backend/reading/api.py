from datetime import UTC, datetime, timedelta
from hashlib import sha256
from uuid import UUID

from fastapi import APIRouter, Request
from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert

from backend.contracts import Rejection
from backend.ingestion.quality import Invalid
from backend.ingestion.sandbox import run
from backend.insights.core import digest
from backend.models import LibraryBook
from backend.models import documents as d
from backend.models import positions as pos
from backend.models import reading_events as events
from backend.planner.api import latest, preview
from backend.planner.domain import RequestPlan
from backend.routes import DB, Principal

from .domain import Claim, Move, Undo, aggregate, effective, pace, validate_claim

router = APIRouter(prefix="/api/v1/reading/{book}", tags=["Reading evidence"])


def library(db, owner, book):
    b = db.scalar(
        select(LibraryBook).where(LibraryBook.id == book, LibraryBook.owner_id == owner)
    )
    if not b:
        raise Rejection(404, "missing", "Book unavailable.")
    return b, digest(
        [owner, b.id, b.title, b.isbn, b.record, b.details.get("edition"), b.pages]
    )


def lock(db, owner):
    db.execute(select(func.pg_advisory_xact_lock(owner.int % (2**63))))


def resource(db, owner, book, doc, edition):
    row = db.execute(
        select(d).where(
            d.c.id == doc,
            d.c.book == book,
            d.c.owner == owner,
            d.c.kind.in_(["pdf", "epub"]),
            d.c.state.in_(["review", "complete", "failed"]),
        )
    ).first()
    if not row:
        raise Rejection(404, "missing", "Reading source unavailable.")
    if sha256(row.original).hexdigest() != row.checksum:
        raise Rejection(409, "integrity", "Source integrity check failed.")
    r = row.report or {}
    try:
        if row.kind == "pdf" and row.state == "failed":
            count = run(row.original, "pdf", inspect=True)["count"]
        else:
            if (
                r.get("version") != row.version
                or r.get("source_sha256") != row.checksum
                or not r.get("units")
                or len(r["units"]) != r.get("expected")
            ):
                raise Invalid("Invalid report")
            count = r["expected"]
        sections = []
        if row.kind == "epub":
            for i, u in enumerate(r["units"]):
                path = r["metadata"]["manifest"][u["chapter"]]["path"]
                if (
                    u["index"] != i
                    or u["location"] != path
                    or u["evidence"][0]["method"] != "epub"
                ):
                    raise Invalid("Invalid spine")
                sections.append(
                    {
                        "location": path,
                        "chapter": u["chapter"],
                        "text": [x["text"] for x in u["evidence"][0]["blocks"]],
                    }
                )
    except (Invalid, KeyError, IndexError, TypeError) as exc:
        raise Rejection(
            422, "unsupported", "Cannot safely open this document."
        ) from exc
    return (
        row,
        {
            "id": doc,
            "stamp": digest([edition, doc, row.version, row.checksum]),
            "kind": row.kind,
            "count": count,
            "version": row.version,
            "chapters": [x["chapter"] for x in sections],
            "quality": row.state,
        },
        sections,
    )


def check_location(meta, sections, unit, block):
    if not 1 <= unit <= meta["count"] or not 0 <= block < (
        len(sections[unit - 1]["text"]) if sections else 1
    ):
        raise Rejection(422, "location", "Location outside this document.")


def rows(db, owner, book):
    return db.execute(
        select(events)
        .where(events.c.owner == owner, events.c.book == book)
        .order_by(events.c.at, events.c.id)
    ).all()


def current(db, owner, book, edition):
    return effective(
        [x for x in rows(db, owner, book) if x.payload["edition"] == edition]
    )


def compatible(active, job):
    key = None
    document = None
    if job["unit"] != "page":
        parts = job["source"].split()
        document = UUID(parts[1])
        key = next(
            (
                x.stamp
                for x in active
                if x.document == document
                and x.payload.get("checksum") == parts[-1]
                and x.payload.get("version") == int(parts[2][1:])
            ),
            None,
        )
    return aggregate(active, job["total"], document, key)


def status(db, owner, book):
    b, edition = library(db, owner, book)
    active = current(db, owner, book, edition)
    physical = aggregate(active, b.pages)
    sources = []
    for file in db.execute(
        select(
            d.c.id,
            d.c.kind,
            d.c.name,
            d.c.version,
            d.c.checksum,
            d.c.state,
            d.c.report["expected"].as_integer().label("size"),
        )
        .where(
            d.c.owner == owner,
            d.c.book == book,
            d.c.kind.in_(["pdf", "epub"]),
            d.c.state.in_(["review", "complete", "failed"]),
        )
        .order_by(d.c.created)
    ):
        if file.state == "failed" and file.kind == "epub":
            continue
        stamp = digest([edition, file.id, file.version, file.checksum])
        sources.append(
            {
                "id": file.id,
                "name": file.name,
                "kind": file.kind,
                "coverage": aggregate(active, file.size, file.id, stamp),
            }
        )
    old = latest(db, owner)
    target = None
    if old:
        job = next(
            (
                j
                for j in old.result["jobs"]
                if j["book"] == str(book) and j["state"] == "active"
            ),
            None,
        )
        if job:
            c = compatible(active, job)
            target = {
                "sequence": old.sequence,
                "unit": job["unit"],
                "baseline": job["offset"],
                "coverage": c,
                "needs_review": c["unique"] != job["offset"]
                or c["continuous"] != c["unique"],
            }
    return {
        "edition": edition,
        "physical": physical,
        "sources": sources,
        "target": target,
        "claims": [
            {
                "id": x.id,
                "first": x.first,
                "last": x.last,
                "day": x.payload["day"],
                "source": x.payload["kind"],
                "document": x.document,
                "printed": x.payload.get("printed"),
                "pace": pace(x),
                "duration": x.payload.get("active")
                or (x.payload.get("minutes") or 0) * 60,
                "at": x.at,
            }
            for x in reversed(active)
        ],
    }


@router.get("")
def summary(book: UUID, user: Principal, db: DB) -> dict:
    return status(db, user[0].id, book)


@router.get("/files/{doc}")
def open_file(book: UUID, doc: UUID, user: Principal, db: DB) -> dict:
    owner = user[0].id
    _, edition = library(db, owner, book)
    _, meta, sections = resource(db, owner, book, doc, edition)
    saved = db.execute(
        select(pos).where(
            pos.c.document == doc, pos.c.owner == owner, pos.c.book == book
        )
    ).first()
    unit, block = 1, 0
    if saved and saved.stamp == meta["stamp"]:
        unit, block = saved.unit, saved.block
        check_location(meta, sections, unit, block)
    return dict(
        **meta,
        unit=unit,
        block=block,
        revision=saved.revision if saved else 0,
        updated=saved.at if saved else None,
    )


@router.get("/files/{doc}/{unit}")
def content(
    book: UUID, doc: UUID, unit: int, request: Request, user: Principal, db: DB
) -> dict:
    owner = user[0].id
    _, edition = library(db, owner, book)
    row, meta, sections = resource(db, owner, book, doc, edition)
    if "range" in request.headers:
        raise Rejection(416, "range", "Only complete rendered units are available.")
    check_location(meta, sections, unit, 0)
    if sections:
        return dict(stamp=meta["stamp"], **sections[unit - 1])
    try:
        rendered = run(row.original, "pdf", inspect=True, page=f"view:{unit - 1}")
    except Invalid as exc:
        raise Rejection(422, "render", "Unable to display this PDF page.") from exc
    if rendered["count"] != meta["count"]:
        raise Rejection(409, "changed", "Page count changed.")
    return {"stamp": meta["stamp"], "png": rendered["png"]}


@router.post("/files/{doc}/position")
def move(book: UUID, doc: UUID, data: Move, user: Principal, db: DB) -> dict:
    owner = user[0].id
    lock(db, owner)
    _, edition = library(db, owner, book)
    _, meta, sections = resource(db, owner, book, doc, edition)
    check_location(meta, sections, data.unit, data.block)
    existing = db.execute(
        select(pos).where(
            pos.c.document == doc, pos.c.owner == owner, pos.c.book == book
        )
    ).first()
    if data.stamp != meta["stamp"] or data.revision != (
        existing.revision if existing else 0
    ):
        raise Rejection(409, "stale", "Position changed. Reopen the document.")
    values = {
        "unit": data.unit,
        "block": data.block,
        "revision": data.revision + 1,
        "stamp": data.stamp,
        "at": func.now(),
    }
    db.execute(
        insert(pos)
        .values(owner=owner, book=book, document=doc, **values)
        .on_conflict_do_update(index_elements=[pos.c.document], set_=values)
    )
    return {"revision": data.revision + 1}


@router.post("/events")
def record(book: UUID, data: Claim | Undo, user: Principal, db: DB) -> dict:
    owner = user[0].id
    lock(db, owner)
    b, edition = library(db, owner, book)
    payload = data.model_dump(mode="json")
    history = rows(db, owner, book)
    prior = next((row for row in history if row.id == data.id), None)
    if prior:
        if prior.payload["input"] != payload:
            raise Rejection(
                409, "reused", "Event ID already used for a different request."
            )
        return {"event": data.id, "replayed": True, "summary": status(db, owner, book)}
    if data.edition != edition or not data.confirmed:
        raise Rejection(409, "edition", "Recheck the edition and confirm.")
    active = effective(history)
    if isinstance(data, Undo):
        item = next(
            (
                r
                for r in active
                if r.id == data.undo and r.payload["edition"] == edition
            ),
            None,
        )
        if not item:
            raise Rejection(
                409, "correction", "Claim is unavailable or already withdrawn."
            )
        fields = {
            "document": item.document,
            "stamp": item.stamp,
            "first": item.first,
            "last": item.last,
            "undo": item.id,
        }
        payload["kind"] = "withdrawal"
    else:
        meta = None
        if data.document:
            row, meta, _ = resource(db, owner, book, data.document, edition)
            payload.update(checksum=row.checksum, version=row.version)
        kind = validate_claim(data, edition, b.pages, meta, active)
        if data.active:
            start = datetime.now(UTC) - timedelta(seconds=data.active)
            if db.scalar(
                select(events.c.id)
                .where(
                    events.c.owner == owner,
                    events.c.at > start,
                    events.c.payload["active"].as_integer() > 0,
                )
                .limit(1)
            ):
                raise Rejection(
                    409, "overlap", "Overlapping observation. Submit without time."
                )
        from backend.study import live

        session_id = live(db, owner, book, "digital" if data.document else "physical")
        if session_id:
            payload["session"] = str(session_id)
        payload["kind"] = kind
        fields = {
            "document": data.document,
            "stamp": data.stamp or edition,
            "first": data.first,
            "last": data.last,
        }
    payload["input"] = data.model_dump(mode="json")
    if len(history) >= 4000:
        raise Rejection(409, "limit", "Reading evidence limit reached.")
    saved = db.scalar(
        insert(events)
        .values(owner=owner, book=book, id=data.id, payload=payload, **fields)
        .on_conflict_do_nothing()
        .returning(events.c.id)
    )
    if not saved:
        raise Rejection(409, "conflict", "Event unavailable.")
    return {"event": saved, "replayed": False, "summary": status(db, owner, book)}


@router.post("/revision")
def revise(book: UUID, user: Principal, db: DB) -> dict:
    owner = user[0].id
    lock(db, owner)
    _, edition = library(db, owner, book)
    old = latest(db, owner)
    if not old:
        raise Rejection(409, "plan", "Create a plan in Reading planner first.")
    req = RequestPlan.model_validate(old.inputs)
    goal = next((g for g in req.books if g.book == book and g.state == "active"), None)
    if not goal:
        raise Rejection(409, "plan", "No active goal for this book.")
    job = next(j for j in old.result["jobs"] if j["book"] == str(book))
    active = current(db, owner, book, edition)
    c = compatible(active, job)
    if c["continuous"] != c["unique"]:
        raise Rejection(
            409,
            "gaps",
            "Coverage has gaps. Review unread intervals before using a continuous plan.",
        )
    if c["continuous"] < goal.offset and not old.inputs.get("reason", "").startswith(
        "Reading evidence"
    ):
        raise Rejection(
            409,
            "baseline",
            "Prior position exceeds reported coverage. Reconcile the baseline in Reading planner.",
        )
    req.start = max(req.start, req.local_today())
    req.exceptions = {k: v for k, v in req.exceptions.items() if k >= req.start}
    for g in req.books:
        if g.state != "active":
            continue
        j = next(x for x in old.result["jobs"] if x["book"] == str(g.book))
        if g.begin and g.begin < req.start:
            g.begin = req.start
        if g.days or g.deadline:
            g.days = None
            g.deadline = datetime.fromisoformat(j["last"]).date()
            if g.deadline < req.start:
                raise Rejection(
                    409,
                    "deadline",
                    "Expired deadline. Choose a new date in Reading planner.",
                )
    goal.offset = c["continuous"]
    if not goal.pace:
        last = next(
            (
                r
                for r in reversed(active)
                if r.document == goal.document
                and pace(r)
                and pace(r)["seconds"] % 60 == 0
                and r.last <= job["total"]
            ),
            None,
        )
        goal.observed_units = last.last - last.first + 1 if last else None
        goal.observed_minutes = pace(last)["seconds"] // 60 if last else None
    req.previous = old.id
    req.baseline = True
    req.reason = "Reading evidence · " + str(book)
    data = RequestPlan.model_validate(req.model_dump())
    return {"inputs": data, "preview": preview(data, user, db)}
