"""Current source-bounded learning evidence, not an ability estimate."""

import re
from uuid import UUID

from fastapi import APIRouter

from backend.quiz import Scope, candidate, facts, history
from backend.reading.api import lock
from backend.routes import DB, Principal
from backend.tutor import story

router = APIRouter(prefix="/api/v1/reading/{book}")
PAIR = re.compile(
    r"\b([A-Z][a-z]+) (meets|helps|visits|follows|joins|calls|trusts|fights) ([A-Z][a-z]+)\b"
)
NEEDS = re.compile(r"^([\w-]+) (?:requires?|depends on) ([\w-]+)[.!]?$", re.IGNORECASE)


def summary(records):
    scored = [r for r in records if r["correct"] is not None]
    values = [r["correct"] for r in scored]
    status = "unassessed" if not records else "insufficient"
    if values[-2:] == [False, False]:
        status = "repeated errors"
    elif len(set(values[-3:])) > 1:
        status = "inconsistent"
    elif values[-2:] == [True, True]:
        status = "previously demonstrated"
    elif values and not values[-1]:
        status = "possible gap"
    return {
        "status": status,
        "attempts": len(records),
        "scored": len(values),
        "correct": sum(values),
        "recent": sum(values[-3:]) / len(values[-3:]) if values else None,
        "uncertainty": "high" if len(values) < 3 else "limited sample",
        "last": records[-1]["at"] if records else None,
        "recognition": sum(r["form"] == "choice" for r in scored),
        "recall": sum(r["form"] == "short" for r in scored),
        "explanations": [
            r["id"]
            for r in records
            if r["form"] == "describe" and r["method"] != "skip"
        ],
        "ids": [r["id"] for r in records],
        "misses": [r["ref"] for r in scored if not r["correct"]],
    }


def project(items, past, fiction):
    concepts = {}
    timeline = []
    links = []
    for item in items:
        c = candidate(item, "short", "General", "standard")
        line = item["text"]
        needs = NEEDS.fullmatch(line)
        if c:
            concepts.setdefault(c["concept"], item)
        if needs:
            for w in (needs[1], needs[2]):
                concepts.setdefault(w.casefold(), item)
            links.append(
                {
                    "source": needs[1].lower(),
                    "verb": "requires",
                    "target": needs[2].lower(),
                    "ref": item["ref"],
                }
            )
        if fiction:
            for x, v, y in PAIR.findall(line):
                links.append({"source": x, "verb": v, "target": y, "ref": item["ref"]})
            timeline.append(item)
    results = []
    for word, item in concepts.items():
        records = [r for r in past if r["concept"] == word]
        metrics = summary(records)
        prerequisites = []
        for edge in links:
            if edge["verb"] == "requires" and edge["source"] == word:
                pre = edge["target"]
                prerequisites.append(
                    {
                        "term": pre,
                        "status": summary([r for r in past if r["concept"] == pre])[
                            "status"
                        ],
                    }
                )
        correction = None
        if metrics["misses"]:
            last = next(r for r in reversed(records) if r["correct"] is False)
            correction = {
                "id": last["id"],
                "ref": last["ref"],
                "unit": last["unit"],
                "feedback": last["feedback"],
                "quote": last["evidence"],
            }
        results.append(
            {
                "term": word,
                "review": correction,
                "source": item,
                "prerequisites": prerequisites,
                **metrics,
            }
        )
    return {
        "concepts": results,
        "relations": links,
        "timeline": timeline,
        "story": fiction,
        "recap": items[:5],
    }


@router.post("/learning")
def learning(book: UUID, q: Scope, user: Principal, db: DB):
    owner = user[0].id
    lock(db, owner)
    items = facts(db, owner, book, q)
    return project(items, history(db, owner, book, q, items), story(db, owner, book))
