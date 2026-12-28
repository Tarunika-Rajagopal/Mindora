import asyncio
import base64
import io
import json
import wave
from pathlib import Path
from uuid import uuid4

import httpx
import pytest

from backend.speech import speak, transcribe, validate
from tests.test_identity import api as fixture
from tests.test_reading import account, client

api = fixture


def replay(request):
    root = Path(".local")
    if request.url.path == "/speech-to-text":
        i = 2 if b"codemix" in request.content else int(b"ta-IN" in request.content)
        return httpx.Response(
            200,
            json={
                "transcript": json.loads((root / f"stage10-stt{i}.json").read_text())[
                    "result"
                ]
            },
        )
    if request.url.path == "/translate":
        return httpx.Response(
            200,
            json={
                "translated_text": json.loads(
                    (root / "stage10-translation.json").read_text()
                )["translated"]
            },
        )
    body = json.loads(request.content)
    i = int(body["target_language_code"] == "ta-IN")
    assert body["text"] == json.loads((root / "stage10-answers.json").read_text())[i]
    return httpx.Response(
        200,
        json={
            "audios": [
                base64.b64encode((root / f"answer{i}.wav").read_bytes()).decode()
            ]
        },
    )


def wav(n=16000):
    out = io.BytesIO()
    with wave.open(out, "wb") as f:
        f.setparams((1, 2, 16000, 0, "NONE", "NONE"))
        f.writeframes(bytes(n * 2))
    return out.getvalue()


@pytest.mark.parametrize(
    "body", [b"bad", wav(0), wav(240001), wav()[:-20], bytes(1500001)]
)
def test_audio(body):
    with pytest.raises((ValueError, EOFError, wave.Error)):
        validate(body)


@pytest.mark.parametrize("code", [403, 429, 503])
def test_no_retry(code):
    calls = []

    def handler(r):
        calls.append(1)
        return httpx.Response(code)

    with pytest.raises(httpx.HTTPError):
        transcribe("fixture", wav(), "mixed", httpx.MockTransport(handler))
    assert len(calls) == 1


def test_limits():
    with pytest.raises(ValueError):
        speak("fixture", "a" * 301, "ta-IN")
    with pytest.raises(ValueError):
        transcribe("fixture", wav(), "bad")
    assert validate(wav(240000))[1] == 15


def test_voice_permissions(api, monkeypatch):
    monkeypatch.delenv("VOICE_ENABLED", raising=False)

    async def run():
        async with client(api) as a, client(api) as b:
            await account(a)
            await account(b)
            key = (
                await a.post("/api/v1/library/books/manual", json={"title": "Rain"})
            ).json()["id"]
            path = "/api/v1/reading/" + key
            edition = (await a.get(path)).json()["edition"]
            url = path + "/voice/listen"
            data = {
                "edition": edition,
                "consent": True,
                "audio": base64.b64encode(wav()).decode(),
                "lang": "en-IN",
            }
            assert (await b.post(url, json=data)).status_code == 404
            assert (
                await a.post(url, json=data | {"consent": False})
            ).status_code == 403
            assert (await a.post(url, json=data)).status_code == 403
            assert (
                await a.post(url, json=data | {"audio": "X" * 70})
            ).status_code == 422
            api.state.voice_fixture = httpx.MockTransport(
                lambda r: httpx.Response(200, json={"transcript": "Pages 1 to 5"})
            )
            assert (await a.post(url, json=data)).json() == {
                "confirmed": False,
                "transcript": "Pages 1 to 5",
            }
            assert (await a.get(path)).json()["claims"] == []
            query = {"edition": edition, "question": "Explain"}
            payload = {
                "edition": edition,
                "consent": True,
                "lang": "en-IN",
                "query": query,
                "citation": "0" * 64,
            }
            assert (
                await a.post(path + "/voice/speak", json=payload)
            ).status_code == 409
            assert (
                await a.post(
                    path + "/voice/speak", json=payload | {"text": str(uuid4())}
                )
            ).status_code == 422

    asyncio.run(run())
