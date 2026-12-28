"""Book-scoped notebook and leased reading intervals."""

import re
from typing import Literal
from uuid import UUID, uuid4

from fastapi import APIRouter
from pydantic import Field
from sqlalchemy import delete, func, select, update

from backend.contracts import Rejection
from backend.models import annotations as n
from backend.models import knowledge_maps as maps
from backend.models import study_sessions as s
from backend.reading.api import check_location, library, lock, resource, rows
from backend.reading.domain import Input, Stamp, effective
from backend.routes import DB, Principal

router = APIRouter(prefix="/api/v1/reading/{book}/study")
LEASE = 90


def reject(message="Refresh the notebook to see the latest changes."):
    raise Rejection(409, "study", message)


def scoped(table, owner, book):
    return select(table).where(table.c.owner == owner, table.c.book == book)


def instant(db):
    return db.scalar(select(func.clock_timestamp()))


def intervals(timeline, now):
    totals = {"active": 0, "paused": 0, "interrupted": 0}
    for i, (state, start) in enumerate(timeline):
        if state in totals:
            end = timeline[i + 1][1] if i + 1 < len(timeline) else now
            totals[state] += max(0, end - start)
    return {k: int(v) for k, v in totals.items()}


def history(row, now):
    line = list(row.timeline)
    if row.state == "active" and now >= row.updated.timestamp() + LEASE:
        line.append(["interrupted", row.updated.timestamp() + LEASE])
    return line


def live(db, owner, book, mode=None):
    r = db.execute(scoped(s, owner, book).where(s.c.state == "active")).first()
    if (
        r
        and (not mode or mode == r.mode)
        and history(r, instant(db).timestamp())[-1][0] == "active"
    ):
        return r.id
    return None


class Action(Input):
    action: Literal["start", "pause", "resume", "end", "cancel", "pulse"]
    id: UUID
    revision: int = Field(ge=0, strict=True)
    mode: Literal["digital", "physical"]


@router.post("/session")
def session(book: UUID, data: Action, user: Principal, db: DB):
    owner = user[0].id
    lock(db, owner)
    library(db, owner, book)
    at = instant(db)
    now = at.timestamp()
    r = db.execute(scoped(s, owner, book).where(s.c.id == data.id)).first()
    if data.action == "start":
        if r and r.mode == data.mode:
            return {"id": r.id}
        if data.revision or db.scalar(select(s.c.id).where(s.c.id == data.id)):
            reject()
        if (
            db.scalar(
                select(func.count()).select_from(scoped(s, owner, book).subquery())
            )
            >= 500
        ):
            reject("Session history limit reached.")
        line = []
        target = "active"
    else:
        if not r or data.mode != r.mode or data.revision != r.revision:
            reject()
        line = history(r, now)
        state = line[-1][0]
        if state in ("ended", "cancelled") or now < r.updated.timestamp():
            reject()
        if data.action == "pulse":
            if state != "active":
                reject()
            db.execute(update(s).where(s.c.id == r.id).values(updated=at))
            return {"id": r.id}
        target = {
            "pause": "paused",
            "resume": "active",
            "end": "ended",
            "cancel": "cancelled",
        }[data.action]
        if (
            target == "paused"
            and state != "active"
            or target == "active"
            and state == "active"
        ):
            reject()
        if len(line) > 500 and target not in ("ended", "cancelled"):
            reject("End this session before continuing.")
    if target == "active":
        other = db.execute(
            select(s).where(
                s.c.owner == owner, s.c.state == "active", s.c.id != data.id
            )
        ).first()
        if other:
            old = history(other, now)
            if old[-1][0] == "active":
                reject("Pause your active session in the other book or tab first.")
            db.execute(
                update(s)
                .where(s.c.id == other.id)
                .values(
                    state="paused",
                    timeline=old,
                    updated=at,
                    revision=other.revision + 1,
                )
            )
    values = {
        "updated": at,
        "revision": data.revision + 1,
        "state": target,
        "timeline": line + [[target, now]],
    }
    if r:
        db.execute(update(s).where(s.c.id == r.id).values(**values))
    else:
        db.execute(
            s.insert().values(
                id=data.id, book=book, owner=owner, mode=data.mode, created=at, **values
            )
        )
    return {"id": data.id}


class Note(Input):
    id: UUID | None = None
    revision: int = Field(0, ge=0, strict=True)
    kind: Literal["note", "bookmark", "highlight"] = "note"
    edition: Stamp
    body: str = Field("", max_length=4000)
    concept: str = Field("", max_length=80)
    quote: str = Field("", max_length=1500)
    chapter: str = Field("", max_length=120)
    unit: int | None = Field(None, ge=1, le=100000, strict=True)
    document: UUID | None = None
    stamp: Stamp | None = None
    block: int = Field(0, ge=0, le=100000, strict=True)
    start: int = Field(0, ge=0, le=100000, strict=True)


def anchor(db, owner, b, data, edition):
    a = data.model_dump(mode="json", exclude={"body", "concept", "id", "revision"})
    if data.edition != edition:
        reject()
    if data.document:
        row, m, sections = resource(db, owner, b.id, data.document, edition)
        if data.stamp != m["stamp"] or not data.unit or data.chapter:
            reject()
        check_location(m, sections, data.unit, data.block)
        a.update(
            format=m["kind"],
            version=row.version,
            checksum=row.checksum,
            chapter=sections[data.unit - 1]["location"] if sections else "",
        )
        if sections:
            source = sections[data.unit - 1]["text"][data.block]
            if data.kind == "highlight" and not data.quote.strip():
                reject("Select text in the current passage first.")
            if source[
                data.start : data.start + len(data.quote)
            ] != data.quote or data.start > len(source):
                reject("Selection does not match the source.")
            a["evidence"] = "Verified EPUB selection" if data.quote else "EPUB passage"
        else:
            if data.quote or data.start:
                reject()
            a["evidence"] = "PDF page only"
    else:
        if (
            data.stamp
            or data.block
            or data.start
            or data.unit
            and b.pages
            and data.unit > b.pages
        ):
            reject("Check the printed page.")
        if data.kind != "note" and not (data.unit or data.chapter.strip()):
            reject("Supply a page or chapter.")
        a.update(
            format="physical",
            evidence="User-supplied quotation" if data.quote else "Personal reference",
        )
    return a


# Conservative local concept normalization for review suggestions only.
aliases = {
    word: group.split()[0]
    for group in [
        "plants plant",
        "use uses using",
        "sunlight sunshine solar",
        "energy power",
        "make makes create creates produce produces",
        "food nutrients",
        "learn learning study studying",
        "remember recall retention memory",
        "better improves improve boosts strengthens",
        "reading read reads",
        "books book",
        "water h2o",
        "evaporates evaporation evaporate",
        "heat heating warmth",
        "fast quick rapid",
        "practice repetition repeating review",
        "reduces reduce lowers",
        "stress anxiety",
    ]
    for word in group.split()
}


def concepts(body):
    return {
        aliases.get(w, w)
        for w in re.findall(r"\w+", body.casefold())
        if w
        not in {
            "a",
            "the",
            "in",
            "and",
            "of",
            "is",
            "by",
            "to",
            "for",
            "from",
            "with",
            "an",
            "are",
            "can",
        }
    }


def similar(a, b):
    x, y = concepts(a), concepts(b)
    return bool(x) and (x == y or len(x & y) >= 3 and len(x & y) / len(x | y) >= 0.65)


@router.post("/notes")
def save(book: UUID, data: Note, user: Principal, db: DB):
    owner = user[0].id
    lock(db, owner)
    b, edition = library(db, owner, book)
    if "\x00" in str(data) or any(
        "\x00" in v for v in (data.body, data.concept, data.chapter, data.quote)
    ):
        reject()
    if data.edition != edition:
        reject()
    notes = db.execute(scoped(n, owner, book)).all()
    values = {
        "body": data.body.strip(),
        "concept": data.concept.strip(),
        "updated": instant(db),
        "revision": data.revision + 1,
    }
    if data.id:
        old = next((v for v in notes if v.id == data.id), None)
        if not old or old.revision != data.revision:
            reject()
        if old.anchor["kind"] == "note" and not values["body"]:
            reject("Enter a note.")
        db.execute(update(n).where(n.c.id == data.id).values(**values))
        key = data.id
    else:
        if data.revision or len(notes) >= 500:
            reject("Check notebook capacity or refresh.")
        if data.kind == "note" and not values["body"]:
            reject("Enter a note.")
        a = anchor(db, owner, b, data, edition)
        key = uuid4()
        db.execute(
            n.insert().values(
                id=key,
                owner=owner,
                book=book,
                anchor=a,
                session=live(db, owner, book),
                created=values["updated"],
                **values,
            )
        )
    return {
        "id": key,
        "similar": [v.id for v in notes if v.id != key and similar(v.body, data.body)],
    }


@router.post("/notes/{key}/delete/{revision}")
def remove(book: UUID, key: UUID, revision: int, user: Principal, db: DB):
    owner = user[0].id
    lock(db, owner)
    library(db, owner, book)
    if not db.execute(
        delete(n).where(
            n.c.owner == owner,
            n.c.book == book,
            n.c.id == key,
            n.c.revision == revision,
        )
    ).rowcount:
        reject()
    # Remove historical annotation references from pre-Stage 19 snapshots too.
    for doc, payload in db.execute(
        select(maps.c.document, maps.c.payload).where(
            maps.c.owner == owner, maps.c.book == book
        )
    ):
        if any(node.get("notes") for node in payload["nodes"]):
            payload["nodes"] = [node | {"notes": []} for node in payload["nodes"]]
            db.execute(
                update(maps)
                .where(
                    maps.c.owner == owner, maps.c.book == book, maps.c.document == doc
                )
                .values(payload=payload)
            )
    return {"deleted": True}


@router.get("")
def notebook(book: UUID, user: Principal, db: DB):
    owner = user[0].id
    _b, edition = library(db, owner, book)
    notes = []
    valid = {}
    for row in db.execute(scoped(n, owner, book).order_by(n.c.created.desc())):
        a = row.anchor
        ok = a["edition"] == edition
        if ok and a["document"]:
            key = UUID(a["document"])
            if key not in valid:
                try:
                    valid[key] = resource(db, owner, book, key, edition)[1]["stamp"]
                except Rejection:
                    valid[key] = None
            ok = valid[key] == a["stamp"]
        notes.append(dict(row._mapping, valid=ok))
    now = instant(db).timestamp()
    sessions = []
    claims = effective(rows(db, owner, book))
    for r in db.execute(scoped(s, owner, book).order_by(s.c.created.desc())):
        line = history(r, now)
        linked = [x for x in claims if x.payload.get("session") == str(r.id)]
        sessions.append(
            dict(
                r._mapping,
                state=line[-1][0],
                timeline=line,
                seconds=intervals(line, now),
                events=[x.id for x in linked],
                reported=sum(x.payload.get("minutes") or 0 for x in linked),
            )
        )
    return {"notes": notes, "sessions": sessions}
