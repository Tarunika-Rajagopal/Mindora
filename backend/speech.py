"""Bounded REST speech adapters. Caller owns authorization and reservation."""

import base64
import io
import wave

from backend.transport import channel


def validate(raw, limit=15):
    if len(raw) > 1500000:
        raise ValueError("Audio size")
    with wave.open(io.BytesIO(raw), "rb") as f:
        n = f.getnframes()
        if (
            f.getnchannels() != 1
            or f.getsampwidth() != 2
            or f.getframerate() not in (16000, 22050, 24000, 44100, 48000)
            or not 0 < n <= limit * f.getframerate()
        ):
            raise ValueError("Audio format")
        data = f.readframes(n)
        if len(data) != 2 * n:
            raise ValueError("Truncated audio")
        out = io.BytesIO()
        with wave.open(out, "wb") as clean:
            clean.setparams(f.getparams())
            clean.writeframes(data)
        return out.getvalue(), n / f.getframerate()


def call(key, operation, transport=None, **kwargs):
    with (
        channel("speech", timeout=20, trust_env=False, transport=transport) as client,
        client.stream(
            "POST",
            "https://api.sarvam.ai/" + operation,
            headers={"api-subscription-key": key},
            **kwargs,
        ) as response,
    ):
        response.raise_for_status()
        data = bytearray()
        for part in response.iter_bytes():
            data.extend(part)
            if len(data) > 2500000:
                raise ValueError
        import json

        return json.loads(data)


def transcribe(key, raw, lang, transport=None):
    if lang not in ("en-IN", "ta-IN", "mixed"):
        raise ValueError
    fields = {
        "model": "saaras:v4",
        "mode": "codemix" if lang == "mixed" else "transcribe",
    }
    if lang != "mixed":
        fields["language_code"] = lang
    result = call(
        key,
        "speech-to-text",
        transport,
        data=fields,
        files={"file": ("question.wav", validate(raw)[0], "audio/wav")},
    )
    text = result["transcript"]
    if (
        not isinstance(text, str)
        or not text.strip()
        or len(text) > 400
        or not text.isprintable()
    ):
        raise ValueError("Check transcript")
    return text.strip()


def speak(key, text, lang, voice=None, transport=None):
    if lang not in ("ta-IN", "en-IN") or not 1 <= len(text) <= 300:
        raise ValueError
    body = {
        "model": "bulbul:v4-flash",
        "text": text,
        "target_language_code": lang,
        "speech_sample_rate": 22050,
        "output_audio_codec": "wav",
    }
    if voice:
        if voice not in ("simran_en_customer", "shubh_enhi_ads"):
            raise ValueError
        body["speaker"] = voice
    result = call(key, "text-to-speech", transport, json=body)
    (audio,) = result["audios"]
    return validate(base64.b64decode(audio, validate=True), 30)[0]
