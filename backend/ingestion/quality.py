"""Deterministic observations. Quality flags are not accuracy estimates."""

import unicodedata
from datetime import UTC, datetime


class Invalid(ValueError):
    pass


def require(condition, message="Unsupported or damaged document."):
    if not condition:
        raise Invalid(message)


def clean(text):
    require(
        isinstance(text, str) and len(text) <= 100000,
        "Text exceeds the safe extraction limit or has invalid structure.",
    )
    return text.replace("\0", "\ufffd")


def observation(method, version, blocks, **details):
    require(len(blocks) <= 1500)
    for i, b in enumerate(blocks):
        b["order"] = i
        b["text"] = clean(b["text"])
    raw = "\n".join(b["text"] for b in blocks)
    require(len(raw) <= 100000)
    normalized = unicodedata.normalize(
        "NFC", raw.replace("\r\n", "\n").replace("\r", "\n")
    )
    issues = []
    if sum(c.isalnum() for c in raw) < 8:
        issues.append("little or no text")
    invalid = sum(
        c == "\ufffd"
        or (not c.isprintable() and not c.isspace() and c not in "\u200c\u200d")
        for c in raw
    )
    if invalid:
        issues.append("unreliable characters")
    if method == "ocr" and (
        not blocks or any(b.get("score") is None or b["score"] < 0.83 for b in blocks)
    ):
        issues.append("weak or absent OCR score")
    return dict(
        method=method,
        engine=version,
        raw=raw,
        normalized=normalized,
        blocks=blocks,
        issues=issues,
        invalid_character_ratio=invalid / max(1, len(raw)),
        at=datetime.now(UTC).isoformat(),
        **details,
    )


def unit(index, location, evidence, reason, flags=None, **extra):
    chosen = evidence[-1]
    warnings = list(flags or []) + chosen["issues"]
    if (
        len(evidence) > 1
        and evidence[0]["raw"].strip()
        and evidence[0]["normalized"].strip() != chosen["normalized"].strip()
    ):
        warnings.append("conflicting native and OCR text")
    return dict(
        index=index,
        location=location,
        evidence=evidence,
        selected=len(evidence) - 1,
        reason=reason,
        mapping="source order only",
        printed=None,
        warnings=warnings,
        **extra,
    )


def validate(units, count):
    require(
        1 <= count <= 32 and [u["index"] for u in units] == list(range(count)),
        "Missing or duplicate source index.",
    )
    require(len({u["location"] for u in units}) == count, "Duplicate source location.")
    seen = {}
    for u in units:
        require(
            u["evidence"] and 0 <= u["selected"] < len(u["evidence"]),
            "Missing extraction evidence.",
        )
        if u["location"].startswith(("pdf:", "scan:")):
            require(
                u["location"].endswith(":" + str(u["index"] + 1)),
                "Incorrect source location.",
            )
        value = u["evidence"][u["selected"]]["normalized"].strip()
        if value and value in seen:
            for item in (u, seen[value]):
                if "repeated text" not in item["warnings"]:
                    item["warnings"].append("repeated text")
        seen[value] = u
    for u in units:
        u["quality"] = "review" if u["warnings"] else "accepted"
    return units
