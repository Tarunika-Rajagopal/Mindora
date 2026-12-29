"""Interactive, loopback-only inspection of paid Sarvam features."""

import os
from decimal import Decimal, InvalidOperation
from pathlib import Path

import uvicorn


def configure(balance: int, cap: int):
    if not 1 <= cap <= min(90, balance - 450) or balance > 9999999:
        raise SystemExit("Invalid ceiling or insufficient balance above reserve.")
    path = Path(__file__).resolve().parents[2] / ".env"
    key = os.environ.get("SARVAM_API_KEY", "")
    if not key and path.is_file():
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "SARVAM_API_KEY":
                key = value.strip().strip('"').strip("'")
                break
    if (
        not key
        or not key.isascii()
        or not key.isprintable()
        or any(ch.isspace() for ch in key)
    ):
        raise SystemExit("Set SARVAM_API_KEY privately in the root .env file.")
    os.environ.update(APP_ENV="development", SARVAM_API_KEY=key)
    for prefix in ("GUIDE_", "INSIGHT_", "TUTOR_", "VOICE_", "EMBED_"):
        options = {
            "ENABLED": "yes",
            "SPENDING": "explicitly-approved",
            "DISCLOSURE": "approved",
            "PRICE_AND_CONVERSION": "verified",
            "MODEL": "embeddinggemma-2" if prefix == "EMBED_" else "sarvam-105b",
            "MAX_TOKENS": "768" if prefix == "GUIDE_" else "256",
            "MAX_BYTES": "4096",
            "TIMEOUT": "20" if prefix == "GUIDE_" else "10",
            "REQUEST_CAP": "1",
            "BOUND": "1",
            "STAGE": str(cap),
            "BALANCE": str(balance),
            "GROUP_LEFT": str(cap),
            "DEV_LEFT": str(cap),
            "RETRIES": "0",
        }
        os.environ.update({prefix + k: v for k, v in options.items()})
    os.environ.update(
        AKSHAR_SPENDING="explicitly-approved",
        AKSHAR_STAGE_CAP=str(cap),
        AKSHAR_GROUP_LEFT=str(cap),
        AKSHAR_DEV_LEFT=str(cap),
        AKSHAR_BALANCE=str(balance),
        AKSHAR_PAGE_BOUND="1",
    )


def launch():
    print(
        "Paid Sarvam guides, tutor, speech, translation and single-page OCR for trusted local readers. Each operation reserves one credit."
    )
    print(
        "Verify prices, taxes and credit conversion first. Voice clips are limited to 15 seconds."
    )
    print(
        "The shared ceiling includes prior reservations. The 450-credit reserve stays protected."
    )
    try:
        balance = int(Decimal(input("Current verified credit balance: ").strip()))
        cap = int(input("Shared ledger ceiling in credits (1 to 90): "))
    except (InvalidOperation, ValueError, OverflowError):
        raise SystemExit("Invalid balance or ceiling.") from None
    if not 1 <= cap <= min(90, balance - 450) or balance > 9999999:
        raise SystemExit("Invalid ceiling or insufficient balance above reserve.")
    if (
        input(
            "Confirm one credit covers an operation and authorize paid features up to that ceiling. Type ENABLE: "
        )
        != "ENABLE"
    ):
        raise SystemExit("Paid guides remain off.")
    configure(balance, cap)
    uvicorn.run(
        "backend.main:app",
        host="127.0.0.1",
        port=8000,
        access_log=False,
        proxy_headers=False,
    )


if __name__ == "__main__":
    launch()
