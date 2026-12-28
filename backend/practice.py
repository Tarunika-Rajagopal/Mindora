"""Evidence-based practice and optional final teach-back."""

import re
from datetime import UTC, datetime
from typing import Literal
from uuid import UUID

from fastapi import APIRouter
from pydantic import Field
from sqlalchemy import select

from backend.contracts import Rejection
from backend.insights.core import digest
from backend.learning import learning
from backend.memory import project
from backend.models import insights
from backend.models import teachbacks as attempts
from backend.quiz import Scope, candidate
from backend.reading.api import status
from backend.retrieval import rank
from backend.routes import DB, Principal

router = APIRouter(prefix="/api/v1/reading/{book}")


class Practice(Scope):
    goal: Literal["Daily life", "Programming", "Reflection"] = "Daily life"
    final: bool = False


class Answer(Practice):
    id: UUID
    ref: str = Field(pattern="^[0-9a-f]{64}$")
    recall: str = Field(max_length=100)
    response: str = Field(min_length=1, max_length=1500)
    method: Literal["written", "oral"]
    confirmed: Literal[True]


def assess(term, key, recall, response):
    words = set(re.findall(r"\w+", response.casefold()))
    linked = term in words
    action = bool(
        words
        & {
            "try",
            "test",
            "choose",
            "use",
            "check",
            "compare",
            "change",
            "apply",
            "write",
            "would",
            "build",
        }
    )
    reason = bool(words & {"because", "since", "therefore", "so"})
    unsure = bool(words & {"unsure", "maybe", "unknown"}) or len(words) < 4
    result = (
        "uncertain"
        if unsure
        else "supported structure"
        if linked and action and reason
        else "partial"
        if linked
        else "unlinked"
    )
    return {
        "recall": recall.strip().casefold() == key,
        "application": result,
        "feedback": "Check the proposed outcome against the passage."
        if result == "supported structure"
        else f"Connect {term} to one concrete decision and explain why. Compare with the source.",
    }


def follow(term, response):
    options = [
        f"How would you test a different outcome for {term}?",
        f"What evidence justifies your decision about {term}?",
        f"Which alternative use of {term} would you reject and why?",
    ]
    try:
        scores = rank(response, options)[2]
        return options[int(scores.argmax())], "local MiniLM and lexical ranking"
    except (ValueError, OSError, RuntimeError):
        return options[1], "fixed fallback"


def context(db, user, book, q):
    owner = user[0].id
    report = learning(book, q, user, db)
    coverage = next(
        s["coverage"]
        for s in status(db, owner, book)["sources"]
        if s["id"] == q.document
    )
    complete = coverage["remaining"] == 0
    if q.final and not complete:
        raise Rejection(
            409, "completion", "Confirm all document units before a final review."
        )
    cards = project(db, owner, book, q, report["concepts"], datetime.now(UTC))
    bank = {}
    for card in cards:
        item = card["source"]
        c = candidate(item, "short", "General", "standard")
        if c and c["concept"] == card["term"]:
            bank[item["ref"]] = (card, c)
    past = [
        r
        for r in db.scalars(
            select(attempts.c.result)
            .where(
                attempts.c.owner == owner,
                attempts.c.book == book,
                attempts.c.document == q.document,
                attempts.c.stamp == q.stamp,
            )
            .order_by(attempts.c.at.desc())
            .limit(200)
        )
        if r["ref"] in bank
    ]
    return bank, past, coverage


@router.post("/practice")
def practice(book: UUID, q: Practice, user: Principal, db: DB) -> dict:
    bank, past, coverage = context(db, user, book, q)
    settings = (
        db.scalar(
            select(insights.c.settings).where(
                insights.c.owner == user[0].id, insights.c.book == book
            )
        )
        or {}
    )
    genre = settings.get("override") or "General"
    gaps = [
        card["term"]
        for card, _ in bank.values()
        if card["status"] in {"possible gap", "inconsistent", "repeated errors"}
    ]
    result = {
        "coverage": coverage,
        "genre": genre,
        "history": past,
        "gaps": gaps,
        "task": None,
    }
    if not bank:
        return result

    def priority(ref):
        card = bank[ref][0]
        return (
            sum(p["ref"] == ref and p["final"] == q.final for p in past),
            card["term"] not in gaps,
            card["estimate"] if card["estimate"] is not None else 1,
        )

    ref = min(bank, key=priority)
    card, c = bank[ref]
    term = card["term"]
    goal = q.goal
    exercise = {
        "Programming": f"Write pseudocode that models {term}. Choose an input and explain a test case.",
        "Daily life": f"A colleague needs to decide whether to use {term} in a project. What would you try first and why?",
        "Reflection": f"How would {term} change a choice you made recently? Explain why.",
    }[goal]
    if genre == "Fiction":
        exercise += (
            " Compare with a character's choice only if the passage supports it."
        )
    if q.final:
        exercise = "Teach the idea to a new reader. " + exercise
    level = (
        "guided"
        if term in gaps or (past and not past[0]["recall"])
        else "challenge"
        if past and past[0]["application"] == "supported structure"
        else "standard"
    )
    if level == "challenge":
        exercise += " Give a counterexample."
    if level == "guided":
        exercise += " Start with 'I would … because …'."
    result["task"] = {
        "ref": ref,
        "unit": card["source"]["unit"],
        "prompt": c["prompt"],
        "exercise": exercise,
        "level": level,
        "status": card["status"],
        "estimate": card["estimate"],
    }
    return result


@router.post("/practice/answer")
def answer(book: UUID, q: Answer, user: Principal, db: DB) -> dict:
    bank, _, _ = context(db, user, book, q)
    if q.ref not in bank or not q.response.strip() or "\x00" in q.response + q.recall:
        raise Rejection(
            422, "evidence", "Use a current exercise and a confirmed explanation."
        )
    owner = user[0].id
    key = digest([owner, book, q.id])
    signature = digest(q.model_dump(mode="json"))
    old = db.scalar(
        select(attempts.c.result).where(
            attempts.c.owner == owner,
            attempts.c.book == book,
            attempts.c.question == key,
        )
    )
    if old:
        if old["signature"] != signature:
            raise Rejection(409, "changed", "This submission has already been used.")
        return old
    card, c = bank[q.ref]
    term = card["term"]
    question, method = follow(term, q.response)
    result = assess(term, c["key"], q.recall, q.response) | {
        "ref": q.ref,
        "goal": q.goal,
        "method": q.method,
        "final": q.final,
        "response": q.response,
        "term": term,
        "source": card["source"],
        "follow": question,
        "selection": method,
        "signature": signature,
        "at": datetime.now(UTC).isoformat(),
    }
    db.execute(
        attempts.insert().values(
            owner=owner,
            book=book,
            document=q.document,
            stamp=q.stamp,
            question=key,
            result=result,
        )
    )
    return result
