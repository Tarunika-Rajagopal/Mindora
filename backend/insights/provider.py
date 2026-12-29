"""One bounded choice among verified labels and original reading prompts."""

import json
import os
import re
from typing import Literal
from uuid import uuid4

import httpx
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import func, select, update
from sqlalchemy.dialects.postgresql import insert

from backend.models import insight_usage as ledger
from backend.models import usage as parse
from backend.transport import channel

MODEL = "sarvam-105b"
EMBEDDING_MODEL = "embeddinggemma-2"
PROMPTS = {
    "compare": "Compare two passages and note what changed.",
    "explain": "Explain one idea in your own words, then check the passage.",
}


class Choice(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    prompt: Literal["compare", "explain"]
    genre: str = Field(max_length=32)
    source: str = Field(pattern=r"^E[1-9][0-9]{0,3}$")


def config(prefix="INSIGHT_"):
    def value(k):
        return os.getenv(prefix + k, "")

    def number(k):
        v = value(k)
        return int(v) if re.fullmatch("[0-9]{1,7}", v) else 0

    return dict(
        key=os.getenv("SARVAM_API_KEY", ""),
        model=value("MODEL"),
        enabled=value("ENABLED") == "yes"
        and value("SPENDING") == "explicitly-approved"
        and value("DISCLOSURE") == "approved",
        verified=value("PRICE_AND_CONVERSION") == "verified",
        **{
            k.lower(): number(k)
            for k in (
                "MAX_BYTES",
                "MAX_TOKENS",
                "TIMEOUT",
                "STAGE",
                "GROUP_LEFT",
                "DEV_LEFT",
                "BALANCE",
                "BOUND",
                "REQUEST_CAP",
            )
        },
        retries=value("RETRIES"),
    )


def blocked(p, consent, *, guide=False, embedding=False):
    if not consent:
        return "Consent required"
    expected = EMBEDDING_MODEL if embedding else MODEL
    if not p["enabled"] or not p["key"].strip() or p["model"] != expected:
        return "Provider disabled"
    if (
        not p["verified"]
        or not 0 < p["bound"] <= p["request_cap"]
        or p["retries"] != "0"
        or not 0 < p["timeout"] <= (20 if guide else 10)
        or not 0 < p["max_tokens"] <= (768 if guide else 256)
        or not 0 < p["max_bytes"] <= 4096
    ):
        return "Unverified pricing or limits"
    if p["bound"] > min(
        p["stage"], p["group_left"], 90, p["dev_left"], 650, p["balance"] - 450
    ):
        return "Budget unavailable"


def reserve(engine, p, owner, book, key, consent, size, operation="motivation_genre"):
    embedding = operation == "passage_ranking"
    if blocked(
        p, consent, guide=operation == "reading_guide", embedding=embedding
    ) or not 0 < size <= (1500000 if operation == "stt" else p["max_bytes"]):
        return None
    with engine.begin() as c:
        c.execute(select(func.pg_advisory_xact_lock(-404)))

        def total(t):
            q = select(func.sum(func.coalesce(t.c.confirmed, t.c.reserved)))
            return c.scalar(q.where(t.c.state != "released") if t is ledger else q) or 0

        amount = total(ledger) + p["bound"]
        if amount > p["stage"] or amount + total(parse) > min(
            90, p["group_left"], 650, p["dev_left"], p["balance"] - 450
        ):
            return None
        return c.scalar(
            insert(ledger)
            .values(
                request=uuid4(),
                owner=owner,
                book=book,
                fingerprint=key,
                terms={
                    "model": p["model"],
                    "operation": operation,
                    "provider": "sarvam",
                    "unit": "credits",
                    "input_bytes": size,
                    "estimated_tokens": None
                    if operation in ("stt", "tts", "translate")
                    else size + (768 if operation == "reading_guide" else 256),
                    "max_output": 0 if embedding else p["max_tokens"],
                },
                reserved=p["bound"],
                state="reserved",
            )
            .on_conflict_do_nothing()
            .returning(ledger.c.request)
        )


def transition(engine, request, before, after, receipt=None):
    if (before, after) not in {
        ("reserved", "released"),
        ("reserved", "submitted"),
        ("submitted", "received"),
        ("submitted", "unknown"),
    }:
        raise ValueError
    with engine.begin() as c:
        if not c.execute(
            update(ledger)
            .where(ledger.c.request == request, ledger.c.state == before)
            .values(state=after, receipt=receipt, updated=func.now())
        ).rowcount:
            raise ValueError


def payload(options, p):
    return json.dumps(
        {
            "model": MODEL,
            "max_tokens": p["max_tokens"],
            "reasoning_effort": None,
            "messages": [
                {
                    "role": "system",
                    "content": "Select a supported genre and matching source ID from data. Choose compare or explain for a reading prompt. No new facts. Return JSON only.",
                },
                {"role": "user", "content": json.dumps(options)},
            ],
            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "name": "reading",
                    "strict": True,
                    "schema": Choice.model_json_schema(),
                },
            },
        }
    ).encode()


def parse_response(raw, options):
    if len(raw) > 16384:
        raise ValueError
    data = json.loads(raw)
    (item,) = data["choices"]
    if item["finish_reason"] != "stop":
        raise ValueError
    answer = Choice.model_validate_json(item["message"]["content"])
    if answer.source not in options.get(answer.genre, []):
        raise ValueError
    usage = data.get("usage") or {}
    receipt = {
        k: v
        for k, v in usage.items()
        if k in ("prompt_tokens", "completion_tokens") and type(v) is int and v >= 0
    }
    if re.fullmatch(r"[\w-]{1,128}", str(data.get("id", ""))):
        receipt["id"] = data["id"]
    return answer, receipt


def assist(engine, p, owner, book, key, consent, result, transport=None):
    reason = blocked(p, consent)
    if reason:
        return reason
    g = result["genre"]
    if g["conflict"] or not g["references"]:
        return "Insufficient support"
    options = {k: v[:3] for k, v in g["references"].items()}
    body = payload(options, p)
    req = reserve(engine, p, owner, book, key, consent, len(body))
    if not req:
        return "Budget, size or duplicate restriction"
    transition(engine, req, "reserved", "submitted")
    failure = "Invalid provider response"
    try:
        with (
            channel(
                "language", timeout=p["timeout"], transport=transport, trust_env=False
            ) as client,
            client.stream(
                "POST",
                "https://api.sarvam.ai/v1/chat/completions",
                content=body,
                headers={
                    "api-subscription-key": p["key"],
                    "Content-Type": "application/json",
                },
            ) as response,
        ):
            if response.status_code != 200:
                failure = {429: "Rate limited", 401: "Authentication failed"}.get(
                    response.status_code, "Provider unavailable"
                )
                raise ValueError
            raw = bytearray()
            for part in response.iter_bytes():
                raw.extend(part)
                if len(raw) > 16384:
                    raise ValueError
            candidate, receipt = parse_response(raw, options)
    except (
        httpx.HTTPError,
        TypeError,
        KeyError,
        ValueError,
        AttributeError,
        RecursionError,
    ) as exc:
        if isinstance(exc, httpx.TimeoutException):
            failure = "Provider timeout"
        transition(engine, req, "submitted", "unknown", {"failure": failure})
        return failure
    transition(engine, req, "submitted", "received", receipt)
    result.update(
        mode="Validated AI selection" if transport is None else "Simulated selection",
        ai=candidate.model_dump(),
        practice=PROMPTS[candidate.prompt],
        model=MODEL,
    )
    return None
