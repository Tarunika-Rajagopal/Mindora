from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert

from backend.catalog.domain import Edition, view
from backend.contracts import Rejection
from backend.models import LibraryBook


def manual_entry(data):
    return Edition(**data.model_dump(), origin="manual", retrieved=datetime.now(UTC))


def saved(row):
    item = Edition(
        **row.details,
        title=row.title,
        origin=row.origin,
        record=row.record,
        isbn=row.isbn,
        pages=row.pages,
    )
    return view(item, row.id)


def add(db, owner, item):
    columns = {"origin", "record", "isbn", "title", "pages"}
    row = db.scalar(
        insert(LibraryBook)
        .values(
            owner_id=owner,
            **item.model_dump(include=columns),
            details=item.model_dump(mode="json", exclude=columns),
        )
        .on_conflict_do_nothing()
        .returning(LibraryBook)
    )
    if row is None:
        raise Rejection(
            409,
            "duplicate",
            "This ISBN or source edition is already in your library. Check the existing details.",
        )
    return saved(row)


def own(owner):
    return select(LibraryBook).where(LibraryBook.owner_id == owner)


def get(db, owner, key: UUID):
    row = db.scalar(own(owner).where(LibraryBook.id == key))
    if row is None:
        raise Rejection(404, "missing", "Book not found.")
    return saved(row)


def listing(db, owner, page):
    rows = db.scalars(
        own(owner)
        .order_by(LibraryBook.created_at.desc(), LibraryBook.id)
        .offset((page - 1) * 24)
        .limit(24)
    )
    return [saved(r) for r in rows]
