"""Closed vocabulary and source-bound deterministic reading suggestions."""

import json
import re
import unicodedata
from hashlib import sha256

VERSION = {"taxonomy": 1, "schema": 1, "prompt": 1, "rules": 1, "language": "en"}
FIELDS = ("question", "explanation", "graph", "recap", "intensity")
POLICIES = {
    "Fiction": (
        "Interpret a choice",
        "Consider revealed motives",
        "Character ties",
        "Revisit one scene",
        "Optional",
    ),
    "Fantasy": (
        "Recall a world rule",
        "Trace its limits",
        "Characters and factions",
        "Rebuild a setting",
        "Light",
    ),
    "Science fiction": (
        "Infer a consequence",
        "Test an established premise",
        "Technology and events",
        "Trace one consequence",
        "Moderate",
    ),
    "Technical": (
        "Apply a procedure",
        "Walk through a worked example",
        "Concept prerequisites",
        "Reproduce the steps",
        "Practice",
    ),
    "Academic": (
        "Defend a claim",
        "Compare arguments and evidence",
        "Claim dependencies",
        "Teach the argument back",
        "Focused",
    ),
    "Science": (
        "Make a prediction",
        "Connect a mechanism to observations",
        "Supported causal links",
        "Explain the mechanism",
        "Focused",
    ),
    "Self-improvement": (
        "Reflect on a habit",
        "Connect a habit with a goal",
        "Action links",
        "Choose a small experiment",
        "Reflective",
    ),
    "History": (
        "Compare accounts",
        "Place evidence in context",
        "Dated event links",
        "Reconstruct a timeline",
        "Moderate",
    ),
    "Biography": (
        "Reflect on decisions",
        "Consider life stages",
        "People and events",
        "Trace a turning point",
        "Reflective",
    ),
    "Non-fiction": (
        "Identify the main idea",
        "Ask what supports it",
        "Idea links",
        "Restate one point",
        "Moderate",
    ),
    "Other": (
        "Choose a focus",
        "Explore a passage",
        "Reader-selected links",
        "Summarize a passage",
        "Reader choice",
    ),
    "Unknown": (
        "Ask what stands out",
        "Consider an example",
        "Unspecified",
        "Name a takeaway",
        "Optional",
    ),
}
ALIASES = {k.lower(): k for k in POLICIES if k not in ("Unknown", "Other")}
ALIASES.update(
    {
        "novel": "Fiction",
        "புனைகதை": "Fiction",
        "வரலாறு": "History",
        "அறிவியல்": "Science",
        "sci-fi": "Science fiction",
        "programming": "Technical",
        "technical and programming": "Technical",
        "computer programming": "Technical",
        "textbook": "Academic",
        "self-help": "Self-improvement",
        "self-development": "Self-improvement",
        "memoir": "Biography",
        "nonfiction": "Non-fiction",
    }
)
TOPICS = (
    "artificial intelligence",
    "climate",
    "python",
    "mathematics",
    "leadership",
    "robotics",
    "astronomy",
)
INJECTION = re.compile(
    r"ignore.*(instruction|previous|system)|system prompt|developer message|<[^>]*>|javascript:|api.key|reveal.*secret|override.*rules",
    re.IGNORECASE,
)


def digest(x):
    return sha256(json.dumps(x, sort_keys=True, default=str).encode()).hexdigest()


def norm(x):
    return " ".join(unicodedata.normalize("NFKC", x).split()).casefold()


def resolve(book, docs):
    m = book.details
    sources = []
    seen = set()
    excluded = 0

    def add(kind, ref, trust, value, version=1):
        nonlocal excluded
        clean = norm(value)
        if not clean or clean in seen or INJECTION.search(clean):
            excluded += 1
            return
        seen.add(clean)
        sources.append(
            {
                "id": f"E{len(sources) + 1}",
                "source": kind,
                "reference": ref,
                "status": trust,
                "version": version,
                "fingerprint": digest(value),
                "value": clean[:3000],
            }
        )

    trust = "reader supplied" if book.origin == "manual" else "catalog metadata"
    ref = book.record or str(book.id)
    if book.origin == "manual" or book.record:
        for cat in m.get("categories", []):
            add("category", ref, trust, cat)
        if m.get("description"):
            add("description", ref, trust, m["description"])
    for row in docs:
        r = row.report or {}
        units = r.get("units", [])
        if not (
            row.owner == book.owner_id
            and row.book == book.id
            and row.state in ("complete", "review")
            and row.version == r.get("version") == 1
            and r.get("permission") == "local"
            and r.get("source_sha256") == row.checksum
            and len(units) == r.get("expected")
            and len({u.get("location") for u in units}) == len(units)
        ):
            excluded += 1
            continue
        for i, u in enumerate(units):
            ev = u.get("evidence", [])
            j = u.get("selected", -1)
            loc = u.get("location", "")
            if not (
                loc
                and i == u.get("index")
                and 0 <= j < len(ev)
                and (
                    row.kind == "epub"
                    and r.get("metadata", {})
                    .get("manifest", {})
                    .get(u.get("chapter"), {})
                    .get("path")
                    == loc
                    or loc == f"pdf:{i + 1}"
                    and row.kind == "pdf"
                    or loc == f"scan:{i + 1}"
                    and row.kind in ("png", "jpeg")
                )
            ):
                excluded += 1
                continue
            o = ev[j]
            corrected = (
                u.get("correction")
                and u.get("quality") == "corrected"
                and o.get("method") == "correction"
            )
            if not corrected and (
                u.get("quality") != "accepted"
                or u.get("warnings")
                or o.get("issues")
                or o.get("method") not in ("pdf", "epub", "ocr")
            ):
                excluded += 1
                continue
            add(
                row.kind,
                f"{row.id} · {loc} · {j}",
                "reader correction" if corrected else "validated extraction",
                o.get("normalized", ""),
                row.version,
            )
    return sources, excluded


def classify(sources, details):
    hits = {}
    topics = set()
    for s in sources:
        value = s["value"]
        topics.update(
            t for t in TOPICS if re.search(r"\b" + re.escape(t) + r"\b", value)
        )
        # Require an explicit label in prose. A topic or title never proves genre.
        labels = (
            [value]
            if s["source"] == "category"
            else re.findall(
                r"(?:^|\b)(?:genre|category)\s*:\s*([^.;,\n]{1,45})(?=[.;,]|$)", value
            )
        )
        for label in labels:
            genre = ALIASES.get(label.strip())
            if genre and s["id"] not in hits.setdefault(genre, []):
                hits[genre].append(s["id"])
    fiction = {"Fiction", "Fantasy", "Science fiction"}
    conflict = bool(
        details.get("competing")
        or any("conflict" in w.lower() for w in details.get("warnings", []))
        or hits.keys() & fiction
        and hits.keys() - fiction
    )
    ordered = sorted(
        hits, key=lambda k: (k in ("Fiction", "Non-fiction"), -len(hits[k]), k)
    )
    primary = "Unknown" if conflict or not hits else ordered[0]
    support = (
        "Insufficient"
        if primary == "Unknown"
        else "Moderate"
        if len(hits[primary]) > 1
        or any(
            s["status"] != "reader supplied" and s["id"] in hits[primary]
            for s in sources
        )
        else "Low"
    )
    return {
        "suggestion": primary,
        "secondary": [] if conflict else ordered[1:],
        "support": support,
        "topics": sorted(topics),
        "topic_sources": {
            t: [
                s["id"]
                for s in sources
                if re.search(r"\b" + re.escape(t) + r"\b", s["value"])
            ]
            for t in sorted(topics)
        },
        "references": hits,
        "conflict": conflict,
    }


def build(title, sources, excluded, details, settings):
    g = classify(sources, details)
    chosen = settings.get("override") or g["suggestion"]
    policy = dict(zip(FIELDS, POLICIES[chosen]))
    state = (
        "Conflicting"
        if g["conflict"]
        else "Sufficient"
        if g["support"] == "Moderate"
        else "Partial"
        if sources
        else "Title only"
        if title
        else "Insufficient"
    )
    goal = settings.get("goal", "")
    focus = policy["recap"]
    if re.search("exam|study|learn", goal, re.IGNORECASE):
        focus = "Explain one point from memory, then check it against the page"
    elif re.search("relax|enjoy|fun", goal, re.IGNORECASE):
        focus = "Pause at a detail you enjoy and notice why it held your attention"
    elif re.search("work|apply|skill", goal, re.IGNORECASE):
        focus = "Look for one idea you might try in a low-risk example"
    limits = [
        "Genre signals disagree. Check the edition and choose a policy."
        if g["conflict"]
        else "No reliable genre label. Choose a policy or add a category."
        if g["suggestion"] == "Unknown"
        else "Source labels are suggestions. They can be wrong."
    ]
    if excluded:
        limits.append(
            "Some source material was missing, repeated or unsuitable for inference."
        )
    if not sources:
        limits.append(
            "Content unverified. Add a reading goal or a validated source for more specific guidance."
        )
    return {
        "title": title,
        "mode": "Local rules" if sources else "General encouragement",
        "state": state,
        "genre": g,
        "chosen": chosen,
        "policy": policy,
        "encouragement": f"Return to {title} for a short passage. Keep going one passage at a time until you finish."
        if title
        else "Start with a short passage and return to your question as you read.",
        "benefit": f"{policy['explanation']}. This may help you connect new ideas to what you already know.",
        "practice": focus + ".",
        "line": "A page becomes yours when you find a question worth carrying forward.",
        "sources": [{k: v for k, v in s.items() if k != "value"} for s in sources],
        "limits": limits,
        "versions": VERSION,
    }
