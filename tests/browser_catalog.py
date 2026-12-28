"""Test-only ASGI harness. Explicit --live permits just one public request."""

import sys
from time import monotonic

import httpx
import uvicorn

from backend.catalog.providers import Failure, OpenLibrary
from backend.catalog.search import Search
from backend.config import Settings
from backend.main import create_app


def fixture(request):
    title = request.url.params.get("title")
    if title == "Unavailable":
        return httpx.Response(500)
    if title == "No results":
        return httpx.Response(200, json={"docs": []})
    return httpx.Response(
        200,
        json={
            "docs": [
                {
                    "key": "/works/OL1W",
                    "author_name": ["Fixture author"],
                    "editions": {
                        "docs": [
                            {
                                "key": "/books/OL1M",
                                "title": "Test edition",
                                "publish_date": ["2001"],
                                "isbn": ["0141439513"],
                            },
                            {
                                "key": "/books/OL2M",
                                "title": "Test edition",
                                "publish_date": ["2012"],
                                "isbn": ["9780141439518"],
                            },
                        ]
                    },
                }
            ]
        },
    )


class Once(OpenLibrary):
    used = False

    def search(self, q):
        if self.used or q.isbn != "9780141439518":
            raise Failure("test_limit")
        self.used = True
        start = monotonic()
        result = super().search(q)
        print(
            "Validated",
            len(result),
            "in",
            round(monotonic() - start, 2),
            "seconds",
            flush=True,
        )
        return result


class Status(httpx.HTTPTransport):
    def handle_request(self, request):
        r = super().handle_request(request)
        print("Open Library HTTP", r.status_code, flush=True)
        return r


if __name__ == "__main__":
    api = create_app(Settings(environment="test"))
    if sys.argv[1:] == ["--speech-replay"]:
        from tests.test_voice import replay

        api.state.voice_fixture = httpx.MockTransport(replay)
    source = (
        Once(transport=Status())
        if sys.argv[1:] == ["--live"]
        else OpenLibrary(transport=httpx.MockTransport(fixture))
    )
    api.state.catalog = Search([source])
    try:
        uvicorn.run(
            api, host="127.0.0.1", port=8000, access_log=False, proxy_headers=False
        )
    finally:
        print(api.state.catalog.counts, flush=True)
