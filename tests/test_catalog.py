from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

import httpx
import pytest
from pydantic import ValidationError

from backend.catalog.domain import Manual, Query, isbn_pair, rank, view
from backend.catalog.providers import (
    Failure,
    GoogleBooks,
    OpenLibrary,
    fetch,
    observation,
    parse_open,
)
from backend.catalog.search import Search
from backend.contracts import Rejection

ISBN = "9780141439518"


@pytest.mark.parametrize(
    "raw,short,long",
    [
        ("0-306-40615-2", "0306406152", "9780306406157"),
        ("978 0 306 40615 7", "0306406152", "9780306406157"),
        ("0-8044-2957-X", "080442957X", "9780804429573"),
        ("9791090636071", None, "9791090636071"),
    ],
)
def test_conversion(raw, short, long):
    assert isbn_pair(raw) == isbn_pair(long) == (short, long)


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "123",
        "0306406151",
        "9780306406158",
        "978-0/306406157",
        "X306406152",
        "1234567890128",
        "１２３",
    ],
)
def test_bad_isbn(raw):
    with pytest.raises(ValueError):
        isbn_pair(raw)


@pytest.mark.parametrize(
    "params",
    [
        {},
        {"title": " "},
        {"title": "a" * 241},
        {"title": "ok", "page": 11},
        {"author": "A", "page": 0},
        {"isbn": ISBN, "title": "a"},
        {"work": "../admin"},
    ],
)
def test_bounds(params):
    with pytest.raises(ValidationError):
        Query(**params)


def edition(n=1, **kwargs):
    return observation(
        "openlibrary", f"OL{n}M", kwargs.pop("title", "Pride and Prejudice"), **kwargs
    )


def source(reply):
    return OpenLibrary(transport=httpx.MockTransport(lambda req: reply))


def test_title_author_unicode_pagination():
    def handler(request):
        assert request.url.host == "openlibrary.org"
        assert request.url.params["author"] == "கல்கி"
        assert request.url.params["title"] == "பொன்னியின் செல்வன்"
        assert request.url.params["page"] == "2"
        assert "cookie" not in request.headers
        return httpx.Response(
            200,
            json={
                "docs": [
                    {
                        "key": "/works/OL4W",
                        "author_name": ["கல்கி"],
                        "editions": {
                            "docs": [
                                {
                                    "key": "/books/OL4M",
                                    "title": "பொன்னியின் செல்வன்",
                                    "language": ["tam"],
                                    "publish_date": ["1950-10"],
                                }
                            ]
                        },
                    }
                ]
            },
        )

    item = OpenLibrary(transport=httpx.MockTransport(handler)).search(
        Query(title="பொன்னியின் செல்வன்", author="கல்கி", page=2)
    )[0]
    assert item.language == "ta" and item.work == "OL4W" and item.authors == ("கல்கி",)
    assert view(item, uuid4()).precision == "month"


def test_exact_lookup():
    q = Query(isbn="0141439513")
    doc = {
        "ISBN:" + ISBN: {
            "key": "/books/OL123M",
            "title": "Pride and Prejudice",
            "identifiers": {"isbn_13": [ISBN]},
            "number_of_pages": 435,
        }
    }
    item = source(httpx.Response(200, json=doc)).search(q)[0]
    assert item.isbn == ISBN and item.pages == 435 and item.record == "OL123M"
    doc["ISBN:" + ISBN]["identifiers"] = {"isbn_10": ["0306406152"]}
    with pytest.raises(Failure):
        parse_open(doc, q)


def test_unknown_dates_and_destinations():
    item = edition(published="1950")
    result = view(item, uuid4())
    assert result.precision == "year" and result.published == "1950"
    assert result.pages is result.cover_url is result.description is result.isbn is None
    assert (
        not result.authors and result.source_url == "https://openlibrary.org/books/OL1M"
    )
    assert edition(published="Autumn 1900").raw_date == "Autumn 1900"
    with pytest.raises(ValidationError):
        Manual(title="Book", published="2023-02-29")
    with pytest.raises(Failure):
        fetch("https://127.0.0.1/", {}, {}, None)
    with pytest.raises(Failure):
        parse_open(
            {"entries": [{"key": "https://bad.example", "title": "Example"}]},
            Query(work="OL2W"),
        )


def test_reconciliation():
    a = edition(ids=[ISBN], authors=("Jane Austen",), pages=435, language="eng")
    b = edition(
        2, ids=["0141439513"], authors=("Jane Austen",), pages=440, language="tam"
    )
    c = edition(3, authors=("Other",))
    d = edition(4, ids=[ISBN, "0306406152"])
    e = edition(5, title="Pride and Prejudice and Zombies")
    result = rank(
        Query(title=a.title, author="Jane Austen", language="en"), [a, a, b, c, d, e]
    )
    assert len(result) == 5 and result[0].record == "OL1M"
    assert {item.record for item in result} == {f"OL{i}M" for i in range(1, 6)}
    assert result[0].pages == 435 and any("440" in s for s in result[0].competing)
    assert d.isbn is None and d.warnings
    assert rank(Query(isbn=ISBN), [c, a])[0] == a
    assert rank(Query(author="Other"), [b, c])[0] == c
    assert rank(Query(title="Pride"), [b, a]) == rank(Query(title="Pride"), [a, b])
    assert len(rank(Query(title="Pride"), [edition(i) for i in range(20)])) == 12


@pytest.mark.parametrize(
    "code,reason",
    [
        (401, "denied"),
        (403, "denied"),
        (404, "not_found"),
        (429, "limited"),
        (500, "outage"),
        (503, "outage"),
        (302, "redirect"),
    ],
)
def test_errors(code, reason):
    with pytest.raises(Failure) as err:
        source(
            httpx.Response(
                code, headers={"retry-after": "42", "location": "http://localhost"}
            )
        ).search(Query(title="A"))
    assert err.value.reason == reason
    if code in (429, 503):
        assert err.value.delay == 42


@pytest.mark.parametrize(
    "data", [b"not-json", b"[]", b'{"docs":{}}', b"x" * 524289, b'{"docs":[{}]}']
)
def test_bad_data(data):
    with pytest.raises(Failure):
        source(httpx.Response(200, content=data)).search(Query(title="A"))


@pytest.mark.parametrize("error", [httpx.ReadTimeout, httpx.ConnectError])
def test_network(error):
    def fail(request):
        raise error("not for the user")

    with pytest.raises(Failure):
        OpenLibrary(transport=httpx.MockTransport(fail)).search(Query(title="A"))


def test_google_fixture_only():
    with pytest.raises(Failure) as failure:
        GoogleBooks().search(Query(title="A"))
    assert failure.value.reason == "unconfigured"
    key = uuid4().hex

    def handler(request):
        assert request.headers["X-Goog-Api-Key"] == key
        assert key not in str(request.url)
        assert request.url.params["q"] == "intitle:A inauthor:B"
        return httpx.Response(
            200,
            json={
                "items": [
                    {
                        "id": "ref1",
                        "volumeInfo": {
                            "title": "A",
                            "authors": ["B"],
                            "pageCount": 123,
                            "publishedDate": "2020",
                        },
                    }
                ]
            },
        )

    data = GoogleBooks(key, httpx.MockTransport(handler)).search(
        Query(title="A", author="B")
    )
    assert data[0].origin == "google" and data[0].pages == 123
    assert key not in data[0].model_dump_json()


class Sample:
    name = "sample"

    def search(self, q):
        return [edition()]


def test_cache_and_tickets():
    now = [0]
    owner = uuid4()
    engine = Search([Sample()], ttl=10, clock=lambda: now[0])

    def call(_):
        return engine.search(owner, Query(title="a"))

    with ThreadPoolExecutor(4) as workers:
        results = list(workers.map(call, range(4)))
    assert engine.counts["sample", "hit"] == 3
    for params in (
        {"title": "b"},
        {"author": "b"},
        {"title": "a", "author": "B"},
        {"title": "a", "language": "ta"},
        {"title": "a", "page": 2},
        {"isbn": ISBN},
    ):
        now[0] += 2
        assert not engine.search(owner, Query(**params)).cached
    with pytest.raises(Rejection) as limited:
        call(None)
    assert limited.value.args[0] == 429
    now[0] += 2
    assert not call(None).cached
    uid = results[0].items[0].id
    assert engine.resolve(owner, uid).record == "OL1M"
    with pytest.raises(Rejection):
        engine.resolve(uuid4(), uid)
    now[0] += 310
    with pytest.raises(Rejection):
        engine.resolve(owner, uid)
    assert not engine.search(uuid4(), Query(title="a")).cached


def test_partial_failure_and_backoff():
    now = [0]
    engine = Search(
        [source(httpx.Response(429, headers={"Retry-After": "60"})), Sample()],
        clock=lambda: now[0],
    )
    q = Query(title="book")
    owner = uuid4()
    for t in (0, 10):
        now[0] = t
        result = engine.search(owner, q)
        assert result.items and result.issues == {"openlibrary": "limited"}
    assert engine.counts["openlibrary", "requests"] == 1
    assert engine.counts["openlibrary", "failures"] == 1
    assert not source(httpx.Response(200, json={"docs": []})).search(q)
