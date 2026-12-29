from typing import Literal
from uuid import UUID

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert

from backend.catalog.domain import isbn_pair
from backend.contracts import Rejection
from backend.models import LibraryBook
from backend.models import documents as d
from backend.models import insights as cache
from backend.routes import DB, Principal

from . import guide
from .core import INJECTION, POLICIES, VERSION, build, digest, resolve
from .provider import assist, blocked, config

router = APIRouter(prefix="/api/v1", tags=["Book intelligence"])
PATH = "/library/books/{book}/insights"


class Settings(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    goal: str = Field("", max_length=200)
    language: Literal["en"] = "en"
    override: str | None = None
    external: bool = False
    consent: bool = False

    @field_validator("goal", "override")
    @classmethod
    def safe(cls, v, info):
        if v is not None and (
            INJECTION.search(v)
            or any(ord(x) < 32 for x in v)
            or info.field_name == "override"
            and v not in POLICIES
        ):
            raise ValueError
        return v


class Start(Settings):
    kind: Literal["Title", "Author", "ISBN", "Description", "Concept"]
    value: str = Field(min_length=1, max_length=400)
    request_id: UUID | None = Field(default=None, strict=False)


@router.post("/insights/start")
def start(data: Start, user: Principal, db: DB):
    if data.kind == "ISBN":
        try:
            isbn_pair(data.value)
        except ValueError as exc:
            raise Rejection(422, "invalid_isbn", "Check ISBN.") from exc
    if INJECTION.search(data.value) or any(ord(x) < 32 for x in data.value):
        raise Rejection(422, "invalid", "Check input.")
    result = build(
        data.value if data.kind == "Title" else "", [], 0, {}, data.model_dump()
    )
    result.update(selection=data.value, kind=data.kind, goal=data.goal)
    if data.kind != "ISBN":
        result["guide"] = guide.local(data.value, data.goal, data.kind)
        result["guide_source"] = "Local reading prompts"
    if data.external:
        if not data.consent or not data.request_id or data.kind == "ISBN":
            raise Rejection(422, "guide", "Confirm the topic and consent first.")
        plan, reason = guide.paid(
            db.get_bind(),
            user[0].id,
            {"kind": data.kind, "subject": data.value, "goal": data.goal},
            data.request_id,
            data.consent,
        )
        if plan:
            result.update(guide=plan, guide_source="Sarvam-105B")
        else:
            result["guide_notice"] = reason
    return result


def context(db, owner, book, write):
    q = select(LibraryBook).where(LibraryBook.id == book, LibraryBook.owner_id == owner)
    b = db.scalar(q)
    if not b:
        raise Rejection(404, "missing", "Book not found.")
    if write:
        db.execute(select(func.pg_advisory_xact_lock(book.int % (2**63))))
    docs = db.execute(
        select(
            d.c.id,
            d.c.book,
            d.c.owner,
            d.c.kind,
            d.c.version,
            d.c.report,
            d.c.checksum,
            d.c.state,
        )
        .where(d.c.owner == owner, d.c.book == book)
        .order_by(d.c.id)
    )
    sources, n = resolve(b, docs)
    old = db.execute(
        select(cache).where(cache.c.owner == owner, cache.c.book == book)
    ).first()
    fingerprint = digest(
        [
            owner,
            book,
            b.title,
            b.isbn,
            b.record,
            b.origin,
            b.details,
            sources,
            n,
            VERSION,
        ]
    )
    return b, sources, n, old, fingerprint


@router.get(PATH)
def read(book: UUID, user: Principal, db: DB):
    *_, old, key = context(db, user[0].id, book, False)
    valid = old and old.fingerprint == key
    return {
        "options": list(POLICIES),
        "available": not blocked(config(), True),
        "settings": old.settings if old else {},
        "result": old.result if valid else None,
        "stale": bool(old and not valid),
    }


@router.post(PATH)
def generate(book: UUID, data: Settings, user: Principal, db: DB):
    owner = user[0].id
    b, sources, n, old, key = context(db, owner, book, True)
    settings = data.model_dump(exclude={"consent"})
    if "override" not in data.model_fields_set and old:
        settings["override"] = old.settings["override"]
    p = config()
    reason = blocked(p, data.consent) if data.external else None
    if old and old.fingerprint == key and old.settings == settings and not reason:
        return {"result": old.result, "cached": True}
    result = build(b.title, sources, n, b.details, settings)
    result.update(
        goal=data.goal, origin=b.origin, override=settings["override"], fingerprint=key
    )
    if data.external and not reason:
        reason = assist(
            db.get_bind(),
            p,
            owner,
            book,
            digest([key, settings, p["model"]]),
            data.consent,
            result,
        )
    if reason:
        result["limits"].append(reason + ". Local guidance shown.")
        settings["external"] = False
    values = {
        "result": result,
        "settings": settings,
        "fingerprint": key,
        "updated": func.now(),
    }
    db.execute(
        insert(cache)
        .values(owner=owner, book=book, **values)
        .on_conflict_do_update(index_elements=[cache.c.book], set_=values)
    )
    return {"result": result, "cached": False}
