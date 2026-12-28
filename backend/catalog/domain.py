"""Immutable edition observations. Work identifiers never imply edition identity."""

import re
import unicodedata
from datetime import date, datetime
from difflib import SequenceMatcher
from typing import Annotated, Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StringConstraints,
    field_validator,
    model_validator,
)

Text = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=240,
        pattern=r"^[^\x00-\x1f\x7f]+$",
    ),
]
Label = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=80,
        pattern=r"^[^\x00-\x1f\x7f]+$",
    ),
]
Work = Annotated[str, Field(pattern=r"^OL[0-9]{1,15}W$")]


def normalized(value):
    return " ".join(unicodedata.normalize("NFKC", value or "").casefold().split())


def isbn_pair(value: str):
    if (
        not isinstance(value, str)
        or len(value) > 32
        or not re.fullmatch(r"[0-9Xx -]+", value)
    ):
        raise ValueError("Invalid ISBN characters")
    n = value.replace(" ", "").replace("-", "").upper()

    def check13(body):
        return str(-sum(int(c) * (1 + 2 * (i % 2)) for i, c in enumerate(body)) % 10)

    if re.fullmatch("[0-9]{9}[0-9X]", n):
        if sum((10 - i) * (10 if c == "X" else int(c)) for i, c in enumerate(n)) % 11:
            raise ValueError("Incorrect ISBN-10 checksum")
        body = "978" + n[:9]
        return n, body + check13(body)
    if not re.fullmatch(r"97[89][0-9]{10}", n) or check13(n[:12]) != n[-1]:
        raise ValueError("Invalid ISBN-13")
    if n.startswith("979"):
        return None, n
    body = n[3:-1]
    check = -sum((10 - i) * int(c) for i, c in enumerate(body)) % 11
    return body + ("X" if check == 10 else str(check)), n


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    isbn: str | None = Field(None, max_length=32)

    @field_validator("isbn")
    @classmethod
    def clean(cls, v):
        return isbn_pair(v)[1] if v is not None else None


class Query(Input):
    title: Text | None = None
    author: Text | None = None
    language: Label | None = None
    work: Work | None = None
    page: int = Field(1, strict=True, ge=1, le=10)

    @model_validator(mode="after")
    def check(self):
        if self.isbn and self.page != 1:
            raise ValueError("ISBN returns one record")
        if sum(map(bool, [self.title or self.author, self.isbn, self.work])) != 1:
            raise ValueError("Use title or author, ISBN, or an Open Library work")
        return self


class Manual(Input):
    title: Text
    subtitle: Text | None = None
    authors: tuple[Text, ...] = Field((), max_length=12)
    publisher: Text | None = None
    published: Label | None = None
    language: Label | None = None
    edition: Text | None = None
    pages: int | None = Field(None, strict=True, ge=1, le=100000)
    categories: tuple[Text, ...] = Field((), max_length=12)

    @field_validator("published")
    @classmethod
    def valid_date(cls, v):
        if v is not None:
            if not re.fullmatch(r"[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?", v):
                raise ValueError("Expected year, month or date")
            date.fromisoformat(v + "-01" * (2 - v.count("-")))
        return v


class Edition(Manual):
    origin: Literal["manual", "openlibrary", "google"]
    retrieved: datetime
    record: Label | None = None
    work: Work | None = None
    raw_date: Label | None = None
    raw_language: Label | None = None
    cover_id: int | None = Field(None, gt=0, le=999999999999)
    description: str | None = Field(None, max_length=2000)
    warnings: tuple[str, ...] = ()
    competing: tuple[str, ...] = ()
    supplied_isbns: tuple[str, ...] = ()

    @model_validator(mode="after")
    def source(self):
        if self.origin == "manual":
            if self.record or self.work or self.cover_id:
                raise ValueError("Private entry cannot assert a provider")
        elif not re.fullmatch(
            r"OL[0-9]{1,15}M"
            if self.origin == "openlibrary"
            else r"[a-zA-Z0-9_-]{1,64}",
            self.record or "",
        ):
            raise ValueError("Invalid edition ID")
        return self


class View(Edition):
    id: UUID
    isbn10: str | None
    precision: Literal["year", "month", "day"] | None
    source_url: str | None
    cover_url: str | None


def view(item, uid):
    url = None
    if item.origin == "openlibrary":
        url = f"https://openlibrary.org/books/{item.record}"
    elif item.origin == "google":
        url = f"https://books.google.com/books?id={item.record}"
    return View(
        **item.model_dump(),
        id=uid,
        source_url=url,
        isbn10=isbn_pair(item.isbn)[0] if item.isbn else None,
        precision=["year", "month", "day"][item.published.count("-")]
        if item.published
        else None,
        cover_url=f"https://covers.openlibrary.org/b/id/{item.cover_id}-M.jpg"
        if item.cover_id
        else None,
    )


def rank(query, items):
    def score(item):
        title = normalized(query.title)
        value = normalized(item.title)
        author = normalized(query.author)
        return (
            int(bool(query.isbn and query.isbn == item.isbn)),
            int(bool(title and title == value)),
            int(bool(author and any(author in normalized(a) for a in item.authors))),
            SequenceMatcher(None, title, value, autojunk=False).ratio() if title else 0,
            int(
                bool(
                    query.language
                    and normalized(query.language) == normalized(item.language)
                )
            ),
            sum(
                bool(x) for x in (item.isbn, item.publisher, item.pages, item.published)
            ),
        )

    # Deduplicate matching source observations only. Keep differing claims selectable.
    seen = {}
    for item in items:
        key = item.model_dump_json(exclude={"retrieved"})
        seen.setdefault(key, item)
    result = []
    for item in seen.values():
        conflicts = set()
        alternatives = set()
        for other in seen.values():
            if other == item or not (
                (item.isbn and item.isbn == other.isbn)
                or (
                    item.record
                    and (item.origin, item.record) == (other.origin, other.record)
                )
            ):
                continue
            for field in (
                "title",
                "authors",
                "isbn",
                "language",
                "publisher",
                "pages",
                "edition",
                "published",
                "work",
            ):
                a, b = getattr(item, field), getattr(other, field)
                if a and b and a != b:
                    conflicts.add(field)
                    alternatives.add(
                        f"{other.origin} {other.record} · {field}: {str(b)[:240]}"
                    )
        if conflicts:
            item = item.model_copy(
                update={
                    "warnings": item.warnings
                    + ("Conflicting evidence: " + ", ".join(sorted(conflicts)),),
                    "competing": tuple(sorted(alternatives))[:24],
                }
            )
        result.append(item)
    result.sort(
        key=lambda i: (
            i.origin,
            i.record or "",
            i.model_dump_json(exclude={"retrieved"}),
        )
    )
    return sorted(result, key=score, reverse=True)[:12]
