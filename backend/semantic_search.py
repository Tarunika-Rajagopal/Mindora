"""Optional, one-call reranking of already authorized document passages."""

import json

import httpx
import numpy as np

from backend.insights import provider
from backend.insights.core import digest
from backend.transport import channel


def scores(raw, count):
    response = json.loads(raw)
    rows = response["data"]
    if not isinstance(rows, list) or len(rows) != count + 1:
        raise ValueError("Unexpected vector count")
    vectors = np.empty((count + 1, 768), dtype=np.float64)
    for i, row in enumerate(rows):
        values = row["embedding"]
        if (
            type(row["index"]) is not int
            or row["index"] != i
            or not isinstance(values, list)
            or len(values) != 768
            or any(type(v) not in (float, int) or not -2 <= v <= 2 for v in values)
        ):
            raise ValueError("Invalid embedding")
        vectors[i] = values
    norms = np.linalg.norm(vectors, axis=1)
    if np.any(norms < 1e-8):
        raise ValueError("Empty embedding")
    vectors /= norms[:, None]
    usage = response.get("usage") or {}
    tokens = usage.get("prompt_tokens")
    receipt = {"prompt_tokens": tokens} if type(tokens) is int and tokens >= 0 else {}
    return vectors[:-1] @ vectors[-1], receipt


def rerank(engine, owner, book, query, hits, transport=None):
    if (
        not query.semantic
        or not query.consent
        or query.entry
        or not query.document
        or not 2 <= len(hits) <= 3
        or any(
            h.get("kind") not in ("pdf", "epub")
            or h.get("document") != str(query.document)
            or h.get("stamp") != query.stamp
            for h in hits
        )
    ):
        return None
    config = provider.config("EMBED_")
    if provider.blocked(config, True, embedding=True):
        return None
    payload = {
        "model": provider.EMBEDDING_MODEL,
        "input": ["title: none | text: " + hit["text"] for hit in hits]
        + ["task: search result | query: " + query.question],
    }
    body = json.dumps(payload, ensure_ascii=False).encode()
    key = digest([owner, book, query.stamp, payload])
    request = provider.reserve(
        engine, config, owner, book, key, True, len(body), operation="passage_ranking"
    )
    if not request:
        return None
    provider.transition(engine, request, "reserved", "submitted")
    try:
        with (
            channel(
                "language",
                timeout=config["timeout"],
                transport=transport,
                trust_env=False,
            ) as client,
            client.stream(
                "POST",
                "https://api.sarvam.ai/v2/embeddings",
                content=body,
                headers={
                    "api-subscription-key": config["key"],
                    "Content-Type": "application/json",
                },
            ) as response,
        ):
            response.raise_for_status()
            raw = bytearray()
            for chunk in response.iter_bytes():
                raw.extend(chunk)
                if len(raw) > 131072:
                    raise ValueError("Oversized response")
        similarity, receipt = scores(raw, len(hits))
    except (
        httpx.HTTPError,
        ValueError,
        TypeError,
        KeyError,
        AttributeError,
        RecursionError,
    ):
        provider.transition(engine, request, "submitted", "unknown")
        return None
    provider.transition(engine, request, "submitted", "received", receipt)
    return [hits[int(i)] for i in np.argsort(-similarity, kind="stable")]
