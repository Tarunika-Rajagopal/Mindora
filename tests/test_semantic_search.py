import json
from uuid import uuid4

import httpx
import numpy as np
import pytest

from backend import retrieval
from backend.insights import provider
from backend.semantic_search import rerank
from backend.tutor import Query


def test_cache_scope_and_expiry(monkeypatch):
    now = [0]
    calls = []

    def fake(texts):
        calls.extend(texts)
        return np.array([[len(t)] for t in texts])

    monkeypatch.setattr(retrieval, "embed", fake)
    monkeypatch.setattr(retrieval, "monotonic", lambda: now[0])
    cache = retrieval.PassageCache(capacity=2, ttl=5)
    scope = ("reader", "book", "document", "v1")
    assert cache.vectors(scope, ["abc", "a", "a"]).tolist() == [[3], [1], [1]]
    cache.vectors(scope, ["a"])
    assert calls == ["abc", "a"]
    cache.vectors(("other", "book", "document", "v1"), ["a"])
    cache.vectors(("reader", "book", "document", "v2"), ["a"])
    assert len(cache.rows) == 2 and len(calls) == 4
    now[0] = 6
    cache.vectors(("reader", "book", "document", "v2"), ["a"])
    assert len(calls) == 5 and len(cache.rows) == 1


@pytest.mark.parametrize(
    "case",
    [
        "ok",
        "no-consent",
        "note",
        "stale",
        "single",
        "budget",
        "malformed",
        "order",
        "zero",
        "rate",
        "timeout",
    ],
)
def test_rerank(case, monkeypatch):
    doc = uuid4()
    q = Query(
        edition="1" * 64,
        document=doc,
        stamp="2" * 64,
        question="Where?",
        semantic=True,
        consent=case != "no-consent",
    )
    hits = [
        {"kind": "pdf", "document": str(doc), "stamp": q.stamp, "text": t}
        for t in ("North", "East")
    ]
    if case == "stale":
        hits[1]["stamp"] = "3" * 64
    if case == "note":
        hits[0]["kind"] = "Personal note"
    if case == "single":
        hits = hits[:1]
    calls = []
    events = []

    def response(req):
        calls.append(req)
        assert str(req.url) == "https://api.sarvam.ai/v2/embeddings"
        assert json.loads(req.content) == {
            "model": "embeddinggemma-2",
            "input": [
                "title: none | text: North",
                "title: none | text: East",
                "task: search result | query: Where?",
            ],
        }
        if case == "timeout":
            raise httpx.ReadTimeout("timeout")
        if case == "rate":
            return httpx.Response(429)
        data = [
            {"index": i, "embedding": v + [0] * 766}
            for i, v in enumerate([[0, 1], [1, 0], [1, 0]])
        ]
        if case == "malformed":
            data[0]["embedding"] = [0]
        if case == "order":
            data.reverse()
        if case == "zero":
            data[0]["embedding"] = [0] * 768
        return httpx.Response(200, json={"data": data, "usage": {"prompt_tokens": 12}})

    monkeypatch.setattr(
        provider,
        "config",
        lambda prefix: {
            "enabled": True,
            "key": "fixture",
            "model": provider.EMBEDDING_MODEL,
            "verified": True,
            "timeout": 10,
            "stage": 10,
            "group_left": 10,
            "dev_left": 10,
            "balance": 600,
            "max_tokens": 256,
            "max_bytes": 4096,
            "bound": 1,
            "request_cap": 1,
            "retries": "0",
        },
    )
    monkeypatch.setattr(
        provider, "reserve", lambda *a, **kw: None if case == "budget" else uuid4()
    )
    monkeypatch.setattr(provider, "transition", lambda *a: events.append(a[3]))
    out = rerank(None, uuid4(), uuid4(), q, hits, httpx.MockTransport(response))
    if case == "ok":
        assert out == hits[::-1] and events == ["submitted", "received"]
    else:
        assert out is None
    if case in ("no-consent", "note", "stale", "single", "budget"):
        assert not calls and not events
    else:
        assert len(calls) == 1
        if case != "ok":
            assert events == ["submitted", "unknown"]
