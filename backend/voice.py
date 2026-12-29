"""Voice gateway. No persistence of raw audio or automatic external work."""

import base64
import re
import wave
from typing import Literal
from uuid import UUID

import httpx
from fastapi import APIRouter, Request
from pydantic import Field

from backend.contracts import Rejection
from backend.insights import provider
from backend.insights.core import digest
from backend.reading.api import library
from backend.reading.domain import Input, Stamp
from backend.routes import DB, Principal
from backend.speech import call, speak, transcribe, validate
from backend.tutor import Query, ask

router = APIRouter(prefix="/api/v1/reading/{book}/voice")


class Voice(Input):
    edition: Stamp
    consent: bool = Field(strict=True)
    lang: Literal["ta-IN", "en-IN", "mixed"]


class Clip(Voice):
    audio: str = Field(min_length=60, max_length=2000000)


class Translation(Voice):
    text: str = Field(min_length=1, max_length=300)


class Speak(Voice):
    query: Query
    citation: Stamp
    voice: Literal["simran_en_customer", "shubh_enhi_ads"] | None = None


def authorize(db, user, book, data):
    owner = user[0].id
    if library(db, owner, book)[1] != data.edition or not data.consent:
        raise Rejection(403, "consent", "Confirm this edition and permission first.")
    return owner


def send(request, db, owner, book, operation, data, value, fn):
    # Test transport is injected server-side on the isolated browser test app only.
    stub = getattr(request.app.state, "voice_fixture", None)
    if stub is not None:
        return fn("fixture", stub)
    config = provider.config("VOICE_")
    if provider.blocked(config, data.consent) or config["bound"] < 1:
        raise Rejection(403, "disabled", "Speech spending disabled. Use text instead.")
    engine = db.get_bind()
    key = digest([owner, book, operation, data.model_dump(mode="json")])
    receipt = provider.reserve(
        engine, config, owner, book, key, True, len(value), operation=operation
    )
    if not receipt:
        raise Rejection(409, "budget", "Duplicate request or unavailable budget.")
    provider.transition(engine, receipt, "reserved", "submitted")
    try:
        result = fn(config["key"], None)
    except (
        httpx.HTTPError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        EOFError,
        wave.Error,
        RecursionError,
    ) as exc:
        provider.transition(engine, receipt, "submitted", "unknown")
        raise Rejection(
            502, "voice", "Speech service failed. Check billing before trying again."
        ) from exc
    provider.transition(
        engine, receipt, "submitted", "received", {"input_size": len(value)}
    )
    return result


@router.post("/listen")
def listen(book: UUID, data: Clip, request: Request, user: Principal, db: DB):
    owner = authorize(db, user, book, data)
    try:
        audio, _ = validate(base64.b64decode(data.audio, validate=True))
    except (ValueError, EOFError, wave.Error) as e:
        raise Rejection(422, "invalid", "Provide mono PCM WAV up to 15 seconds.") from e
    result = send(
        request,
        db,
        owner,
        book,
        "stt",
        data,
        audio,
        lambda key, t: transcribe(key, audio, data.lang, t),
    )
    return {"transcript": result, "confirmed": False}


@router.post("/translate")
def translate(book: UUID, data: Translation, request: Request, user: Principal, db: DB):
    owner = authorize(db, user, book, data)
    if data.lang == "mixed" or re.search(r"[{}=<>\\`]|\d", data.text):
        raise Rejection(
            422, "language", "Review mixed terms, formulas or numbers manually."
        )

    def convert(key, t):
        result = call(
            key,
            "translate",
            t,
            json={
                "model": "sarvam-translate:v1",
                "input": data.text,
                "source_language_code": data.lang,
                "target_language_code": "en-IN" if data.lang == "ta-IN" else "ta-IN",
            },
        )["translated_text"]
        if (
            not isinstance(result, str)
            or not result.strip()
            or len(result) > 400
            or not result.isprintable()
        ):
            raise ValueError
        return result

    return {
        "proposal": send(
            request, db, owner, book, "translate", data, data.text, convert
        )
    }


@router.post("/speak")
def playback(book: UUID, data: Speak, request: Request, user: Principal, db: DB):
    owner = authorize(db, user, book, data)
    if (
        data.query.external
        or data.query.semantic
        or data.query.edition != data.edition
        or data.lang != data.query.language + "-IN"
    ):
        raise Rejection(422, "scope", "Review language and source.")
    answer = ask(book, data.query, user, db)
    if not answer["sources"] or answer["sources"][0]["id"] != data.citation:
        raise Rejection(409, "stale", "Evidence changed. Ask again.")
    text = answer["quote"] if data.query.level == "direct" else answer["answer"]
    if not 1 <= len(text) <= 300:
        raise Rejection(422, "length", "Answer too long. Use text.")
    raw = send(
        request,
        db,
        owner,
        book,
        "tts",
        data,
        text,
        lambda key, t: speak(key, text, data.lang, data.voice, t),
    )
    return {"wav": base64.b64encode(raw).decode(), "source": data.citation}
