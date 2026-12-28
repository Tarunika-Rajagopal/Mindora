"""Outgoing calls have fixed HTTPS destinations. No links from responses are fetched."""

import json
import logging
import re
from datetime import UTC, datetime
from email.utils import parsedate_to_datetime
from time import monotonic
from typing import Protocol

import httpx

from backend.catalog.domain import Edition, Query, isbn_pair
from backend.transport import channel

LIMIT = 512 * 1024
OL = "https://openlibrary.org"
GOOGLE = "https://www.googleapis.com/books/v1/volumes"
LANG = {
    "eng": "en",
    "tam": "ta",
    "fre": "fr",
    "fra": "fr",
    "spa": "es",
    "hin": "hi",
    "deu": "de",
    "ger": "de",
}


class Failure(Exception):
    def __init__(self, reason, delay=0):
        self.reason = reason
        self.delay = delay


class Provider(Protocol):
    name: str

    def search(self, query: Query) -> list[Edition]: ...


def retry_after(value):
    try:
        return max(1, int(value))
    except (TypeError, ValueError):
        try:
            return max(
                1, (parsedate_to_datetime(value) - datetime.now(UTC)).total_seconds()
            )
        except (TypeError, ValueError, OverflowError, AttributeError):
            return 60


def fetch(url, params, headers, transport):
    if url not in (GOOGLE, OL + "/api/books", OL + "/search.json") and not re.fullmatch(
        r"https://openlibrary\.org/works/OL[0-9]{1,15}W/editions\.json", url
    ):
        raise Failure("destination")
    started = monotonic()
    # HTTPX's info logger includes query strings. Keep request details out of logs.
    for name in ("httpx", "httpcore"):
        logging.getLogger(name).setLevel(logging.WARNING)
    try:
        with (
            channel(
                "metadata",
                timeout=httpx.Timeout(8, connect=5),
                follow_redirects=False,
                transport=transport,
                trust_env=False,
            ) as client,
            client.stream(
                "GET",
                url,
                params=params,
                headers={
                    **headers,
                    "Accept": "application/json",
                    "Accept-Encoding": "identity",
                },
            ) as r,
        ):
            code = r.status_code
            if code == 404:
                raise Failure("not_found")
            if code in (401, 403):
                raise Failure("denied", 300)
            if code in (429, 503):
                raise Failure(
                    "limited" if code == 429 else "outage",
                    retry_after(r.headers.get("Retry-After")),
                )
            if code != 200:
                raise Failure("redirect" if r.is_redirect else "outage")
            if r.headers.get("content-encoding", "identity") != "identity":
                raise Failure("encoding")
            data = bytearray()
            for piece in r.iter_bytes():
                if len(data) + len(piece) > LIMIT:
                    raise Failure("oversize")
                if monotonic() - started > 12:
                    raise Failure("timeout")
                data.extend(piece)
            obj = json.loads(data)
            if not isinstance(obj, dict):
                raise Failure("malformed")
            return obj
    except httpx.TimeoutException:
        raise Failure("timeout") from None
    except httpx.HTTPError:
        raise Failure("connection") from None
    except (ValueError, RecursionError):
        raise Failure("malformed") from None


def values(raw):
    return raw if isinstance(raw, list) else ([] if raw is None else [raw])


def strings(raw):
    output = []
    for v in values(raw):
        if isinstance(v, dict):
            v = v.get("name") or v.get("key")
        if isinstance(v, str) and v.strip() and len(v) <= 240 and v.isprintable():
            output.append(v.strip())
    return tuple(dict.fromkeys(output))[:12]


def first(raw):
    return next(iter(strings(raw)), None)


def number(value, maximum):
    return value if type(value) is int and 0 < value <= maximum else None


def observation(origin, record, title, ids=(), published=None, language=None, **fields):
    valid = set()
    issues = []
    for value in ids:
        try:
            valid.add(isbn_pair(value)[1])
        except ValueError:
            issues.append("Unverified ISBN omitted")
    if len(valid) > 1:
        issues.append("Multiple ISBNs on source record; verify edition")
    lang = first(language)
    code = lang.removeprefix("/languages/").lower() if lang else None
    when = first(published)
    iso = None
    if when and re.fullmatch(r"[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?", when):
        try:
            datetime.fromisoformat(when + "-01" * (2 - when.count("-")))
            iso = when
        except ValueError:
            issues.append("Unverified date")
    return Edition(
        origin=origin,
        record=record,
        title=title,
        retrieved=datetime.now(UTC),
        isbn=next(iter(valid)) if len(valid) == 1 else None,
        supplied_isbns=tuple(
            v
            for v in ids
            if isinstance(v, str) and len(v) <= 32 and re.fullmatch("[0-9Xx -]+", v)
        )[:12],
        published=iso,
        raw_date=when,
        raw_language=lang,
        language=LANG.get(code, code if code and len(code) == 2 else lang),
        warnings=tuple(dict.fromkeys(issues)),
        **fields,
    )


def ol_edition(raw, work=None, authors=()):
    key = raw.get("key")
    if not key:
        key = first(raw.get("identifiers", {}).get("openlibrary"))
    if not key and re.fullmatch(
        r"https://openlibrary.org/books/OL[0-9]+M(/[^?]*)?", str(raw.get("url", ""))
    ):
        key = raw["url"].split("/")[4]
    identifiers = raw.get("identifiers", raw)
    ids = (
        values(identifiers.get("isbn"))
        + values(identifiers.get("isbn_10"))
        + values(identifiers.get("isbn_13"))
    )
    names = strings(
        [a.get("name") for a in values(raw.get("authors")) if isinstance(a, dict)]
    )
    cover = next(iter(values(raw.get("covers"))), None)
    return observation(
        "openlibrary",
        key.removeprefix("/books/"),
        raw.get("title"),
        ids,
        raw.get("publish_date"),
        raw.get("language") or raw.get("languages"),
        work=work,
        authors=names or strings(raw.get("author_name")) or authors,
        subtitle=first(raw.get("subtitle")),
        publisher=first(raw.get("publishers") or raw.get("publisher")),
        pages=number(raw.get("number_of_pages"), 100000),
        edition=first(raw.get("edition_name") or raw.get("physical_format")),
        categories=strings(raw.get("subjects") or raw.get("subject")),
        cover_id=number(raw.get("cover_i") or cover, 999999999999),
    )


def parse_open(obj, q):
    out = []
    if q.isbn:
        key = "ISBN:" + q.isbn
        if not obj:
            return []
        entries = [(obj.get(key), None, ())]
    elif q.work:
        if not isinstance(obj.get("entries"), list):
            raise Failure("malformed")
        entries = [(d, q.work, ()) for d in obj["entries"][:12]]
    else:
        if not isinstance(obj.get("docs"), list):
            raise Failure("malformed")
        entries = []
        for doc in obj["docs"][:12]:
            if not isinstance(doc, dict):
                continue
            work = str(doc.get("key", "")).removeprefix("/works/")
            editions = doc.get("editions")
            if isinstance(editions, dict) and isinstance(editions.get("docs"), list):
                for ed in editions["docs"][:12]:
                    entries.append((ed, work, strings(doc.get("author_name"))))
        if obj["docs"] and not entries:
            raise Failure("no_edition")
    for raw, work, authors in entries:
        try:
            item = ol_edition(raw, work, authors)
            if q.isbn and item.isbn != q.isbn:
                raise Failure("isbn_unconfirmed")
            out.append(item)
        except (ValueError, AttributeError, TypeError):
            continue
    if entries and not out:
        raise Failure("malformed")
    return out


class OpenLibrary:
    name = "openlibrary"

    def __init__(self, contact=None, transport=None):
        self.transport = transport
        self.agent = "BIBLION/0.3"
        if contact and re.fullmatch(r"[\w.+-]+@[\w.-]+", contact, re.ASCII):
            self.agent += f" ({contact})"

    def search(self, q):
        if q.isbn:
            path = "/api/books"
            params = {"bibkeys": "ISBN:" + q.isbn, "format": "json", "jscmd": "data"}
        elif q.work:
            path = f"/works/{q.work}/editions.json"
            params = {"limit": 12, "offset": 12 * (q.page - 1)}
        else:
            path = "/search.json"
            params = {
                "fields": "key,title,author_name,editions,editions.key,editions.title,editions.isbn,editions.language,editions.publisher,editions.publish_date,editions.cover_i",
                "limit": 12,
                "page": q.page,
            }
            if q.title:
                params["title"] = q.title
            if q.author:
                params["author"] = q.author
        obj = fetch(OL + path, params, {"User-Agent": self.agent}, self.transport)
        return parse_open(obj, q)


class GoogleBooks:
    """Separate transient adapter. Never mix Google results into ranked or saved records."""

    name = "google"

    def __init__(self, key=None, transport=None):
        self.key = key
        self.transport = transport

    def search(self, q):
        if not self.key or q.work:
            raise Failure("unconfigured")
        terms = (
            "isbn:" + q.isbn
            if q.isbn
            else " ".join(
                k + ":" + v
                for k, v in (("intitle", q.title), ("inauthor", q.author))
                if v
            )
        )
        obj = fetch(
            GOOGLE,
            {
                "q": terms,
                "maxResults": 12,
                "startIndex": 12 * (q.page - 1),
                "printType": "books",
            },
            {"X-Goog-Api-Key": self.key},
            self.transport,
        )
        if obj.get("totalItems") == 0:
            return []
        if not isinstance(obj.get("items"), list):
            raise Failure("malformed")
        out = []
        for entry in obj["items"][:12]:
            try:
                v = entry["volumeInfo"]
                ids = [
                    x["identifier"]
                    for x in v.get("industryIdentifiers", [])
                    if x["type"] in ("ISBN_10", "ISBN_13")
                ]
                item = observation(
                    "google",
                    entry["id"],
                    v["title"],
                    ids,
                    v.get("publishedDate"),
                    v.get("language"),
                    authors=strings(v.get("authors")),
                    publisher=first(v.get("publisher")),
                    pages=number(v.get("pageCount"), 100000),
                    categories=strings(v.get("categories")),
                    subtitle=first(v.get("subtitle")),
                )
                if not q.isbn or item.isbn == q.isbn:
                    out.append(item)
            except (ValueError, TypeError, KeyError, AttributeError):
                continue
        if obj["items"] and not out:
            raise Failure("malformed")
        return out
