import re
import shutil
from hashlib import sha256
from pathlib import Path
from typing import Annotated, Literal
from uuid import UUID, uuid4

from fastapi import APIRouter, File, Form, Request, Response, UploadFile
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import delete, func, select, update
from sqlalchemy.dialects.postgresql import insert

from backend.contracts import Rejection
from backend.ingestion.quality import Invalid
from backend.ingestion.sandbox import run
from backend.models import LibraryBook
from backend.models import documents as d
from backend.routes import DB, Principal

router = APIRouter(prefix="/api/v1", tags=["Document ingestion"])
BOOK = "/library/books/{book}/documents"
DOC = "/documents/{doc}"
types = {
    "png": ("png", b"\x89PNG\r\n\x1a\n", "image/png"),
    "jpg": ("jpeg", b"\xff\xd8\xff", "image/jpeg"),
    "epub": ("epub", b"PK\x03\x04", "application/epub+zip"),
    "pdf": ("pdf", b"%PDF-", "application/pdf"),
}
types["jpeg"] = types["jpg"]


class Summary(BaseModel):
    id: UUID
    book: UUID
    name: str
    kind: str
    state: str
    size: int
    checksum: str
    attempt: int
    issue: str | None


class Preview(Summary):
    title: str
    expected: int
    unresolved: int
    units: list[dict]


def check_book(db, owner, book):
    if not db.scalar(
        select(LibraryBook.id).where(
            LibraryBook.id == book, LibraryBook.owner_id == owner
        )
    ):
        raise Rejection(404, "missing", "Book not found.")


def owned(db, owner, doc, lock=False):
    q = select(d).where(d.c.id == doc, d.c.owner == owner)
    row = db.execute(q.with_for_update() if lock else q).first()
    if not row:
        raise Rejection(404, "missing", "Document not found.")
    return row


def summary(row):
    return Summary.model_validate(row, from_attributes=True)


def validate(name, mime, data):
    if (
        not name
        or len(name) > 120
        or re.search(r'[\\/:"*?<>|\x00-\x1f\x7f]', name)
        or ".." in name
    ):
        raise Rejection(422, "filename", "Choose a short filename without paths.")
    ext = name.rpartition(".")[2].lower()
    if ext not in types:
        raise Rejection(415, "format", "Choose a PDF, EPUB, PNG or JPEG.")
    kind, magic, expected = types[ext]
    if mime not in (expected, "application/octet-stream") or not data.startswith(magic):
        raise Rejection(415, "signature", "File type and contents do not match.")
    if len(data) > 5242880:
        raise Rejection(413, "size", "File exceeds 5 MiB.")
    return kind, re.sub(r"[^\w .()-]", "_", name)


@router.post(BOOK, status_code=202)
def upload(
    book: UUID,
    principal: Principal,
    db: DB,
    file: Annotated[UploadFile, File()],
    permission: Annotated[str, Form()],
) -> Summary:
    owner = principal[0].id
    check_book(db, owner, book)
    if permission != "local":
        raise Rejection(
            403, "permission", "Confirm your right to process this file locally."
        )
    data = file.file.read(5242881)
    kind, name = validate(file.filename, file.content_type, data)
    checksum = sha256(data).hexdigest()
    db.execute(select(func.pg_advisory_xact_lock(owner.int % 2**62)))
    existing = db.execute(
        select(d).where(d.c.owner == owner, d.c.book == book, d.c.checksum == checksum)
    ).first()
    if existing:
        return summary(existing)
    count = db.scalar(select(func.count()).select_from(d).where(d.c.owner == owner))
    if count >= 20:
        raise Rejection(409, "quota", "Remove a document before uploading more.")
    if shutil.disk_usage(Path.cwd()).free < 1024**3:
        raise Rejection(503, "capacity", "Insufficient local storage.")
    try:
        run(data, kind, True)
    except Invalid as exc:
        raise Rejection(422, "invalid_document", str(exc)) from None
    row = db.execute(
        insert(d)
        .values(
            id=uuid4(),
            owner=owner,
            book=book,
            name=name,
            kind=kind,
            size=len(data),
            checksum=checksum,
            original=data,
            state="queued",
        )
        .returning(d)
    ).one()
    return summary(row)


@router.get(BOOK)
def listing(book: UUID, principal: Principal, db: DB) -> list[Summary]:
    owner = principal[0].id
    check_book(db, owner, book)
    return [
        summary(row)
        for row in db.execute(
            select(*(d.c[k] for k in Summary.model_fields))
            .where(d.c.owner == owner, d.c.book == book)
            .order_by(d.c.created.desc())
        )
    ]


@router.get(DOC)
def detail(doc: UUID, principal: Principal, db: DB) -> Preview:
    row = owned(db, principal[0].id, doc)
    report = row.report or {}
    units = []
    for u in report.get("units", []):
        obs = u["evidence"][u["selected"]]
        units.append(
            {
                "index": u["index"],
                "location": u["location"],
                "quality": u["quality"],
                "reason": u["reason"],
                "method": obs["method"],
                "sample": obs["normalized"][:240],
                "warnings": u["warnings"],
                "label": u.get("label"),
                "external": row.state == "review"
                and row.kind != "epub"
                and u["quality"] == "review"
                and "visually blank" not in u["warnings"]
                and not u.get("correction"),
            }
        )
    return Preview(
        **summary(row).model_dump(),
        title=report.get("metadata", {}).get("title", ""),
        expected=report.get("expected", 0),
        unresolved=sum(x["quality"] == "review" for x in units),
        units=units,
    )


@router.get(DOC + "/original")
def original(doc: UUID, principal: Principal, db: DB):
    row = owned(db, principal[0].id, doc)
    return Response(
        row.original,
        media_type="application/octet-stream",
        headers={
            "Content-Disposition": f'attachment; filename="{doc}.{row.kind}"',
            "Content-Security-Policy": "sandbox",
        },
    )


class Action(BaseModel):
    model_config = ConfigDict(extra="forbid")
    action: Literal["retry", "cancel", "confirm", "correct", "external", "remove"]
    index: int = Field(default=0, ge=0, le=31, strict=True)
    consent: bool = Field(default=False, strict=True)
    text: str = Field(default="", max_length=1500)


@router.post(DOC)
def change(
    doc: UUID, data: Action, principal: Principal, db: DB, request: Request
) -> dict:
    owner = principal[0].id
    row = owned(db, owner, doc, True)
    target = (d.c.owner == owner) & (d.c.id == doc)
    if data.action == "remove":
        db.execute(delete(d).where(target))
        return {"state": "removed"}
    values = {}
    if data.action == "cancel" and row.state in ("queued", "running"):
        values = {"state": "cancelled"}
    elif (
        data.action == "retry"
        and row.state in ("failed", "cancelled")
        and row.attempt < 3
    ):
        values = {"state": "queued", "issue": None}
    elif data.action == "confirm" and row.state == "confirm":
        row.report["association_confirmed"] = True
        values = {
            "report": row.report,
            "state": "review"
            if any(u["warnings"] for u in row.report["units"])
            else "complete",
        }
    elif (
        data.action in ("correct", "external")
        and row.state == "review"
        and data.index < len(row.report["units"])
    ):
        u = row.report["units"][data.index]
        if u["quality"] != "review":
            raise Rejection(
                409, "resolved", "Only unresolved locations can be reviewed."
            )
        if data.action == "external":
            from backend.ingestion.akshar import submit

            if (
                "index" not in data.model_fields_set
                or row.report.get("permission") != "local"
            ):
                raise Rejection(
                    403, "scope", "Explicitly choose an authorized source location."
                )
            result = submit(request.app.state.engine, row, data.index, data.consent)
            db.execute(update(d).where(target).values(report=row.report))
            return result
        from backend.ingestion.quality import observation

        if not data.text.strip() or "\0" in data.text:
            raise Rejection(422, "empty", "Enter the corrected text.")
        u["evidence"].append(
            observation("correction", "owner v1", [{"text": data.text}])
        )
        u.update(selected=len(u["evidence"]) - 1, quality="corrected", correction=True)
        values = {
            "report": row.report,
            "state": "review"
            if any(x["quality"] == "review" for x in row.report["units"])
            else "complete",
        }
    else:
        raise Rejection(409, "transition", "Action unavailable in current state.")
    db.execute(update(d).where(target).values(**values))
    return {"state": values["state"]}
