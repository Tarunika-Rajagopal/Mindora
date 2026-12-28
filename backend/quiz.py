"""Grounded reading checkpoints and immutable response evidence."""

import re
from typing import Literal
from uuid import UUID

from fastapi import APIRouter
from pydantic import Field
from sqlalchemy import select

from backend.contracts import Rejection
from backend.insights.core import POLICIES, digest
from backend.models import insights, study_sessions
from backend.models import quiz_attempts as attempts
from backend.reading.api import current, library, lock
from backend.reading.domain import Input, Stamp
from backend.routes import DB, Principal
from backend.tutor import UNSAFE, Query, corpus, sentences

router = APIRouter(prefix="/api/v1/reading/{book}")
Format = Literal["choice", "short", "describe"]


class Scope(Input):
    edition: Stamp
    document: UUID
    stamp: Stamp


class Checkpoint(Scope):
    basis: Literal["page", "chapter", "session"] = "page"
    interval: int = Field(5, ge=1, le=32, strict=True)
    form: Format | None = None
    focus: Stamp | None = None


class Response(Checkpoint):
    question: Stamp
    response: str = Field(max_length=1000)
    method: Literal["written", "voice", "skip"] = "written"
    confirmed: bool = Field(strict=True)


def facts(db, owner, book, q):
    if library(db, owner, book)[1] != q.edition:
        raise Rejection(409, "edition", "Refresh the book.")
    query = Query(
        edition=q.edition, document=q.document, stamp=q.stamp, question="Evidence"
    )
    result = []
    for meta, block in corpus(db, owner, book, query):
        if UNSAFE.search(block):
            continue
        for line in sentences(block):
            if 12 <= len(line) <= 350 and len(line.split()) >= 3:
                result.append(
                    {
                        **meta,
                        "text": line,
                        "ref": digest([q.stamp, meta["unit"], meta["block"], line]),
                    }
                )
            if len(result) >= 200:
                return result
    return result


def history(db, owner, book, q, items):
    valid = {x["ref"] for x in items}
    rows = db.execute(
        select(attempts)
        .where(
            attempts.c.owner == owner,
            attempts.c.book == book,
            attempts.c.document == q.document,
            attempts.c.stamp == q.stamp,
        )
        .order_by(attempts.c.at)
    )
    return [
        r.result | {"at": r.at.isoformat()} for r in rows if r.result["ref"] in valid
    ]


def count(db, owner, book, q, items):
    if not items:
        return 0
    if q.basis == "session":
        ids = {
            e.payload.get("session")
            for e in current(db, owner, book, q.edition)
            if e.document == q.document
            and e.stamp == q.stamp
            and any(e.first <= x["unit"] <= e.last for x in items)
        }
        return sum(
            str(i) in ids
            for i in db.scalars(
                select(study_sessions.c.id).where(
                    study_sessions.c.owner == owner,
                    study_sessions.c.book == book,
                    study_sessions.c.state == "ended",
                )
            )
        )
    if (items[0]["kind"] == "pdf") != (q.basis == "page"):
        return 0
    return len({v["unit"] for v in items})


def difficulty(past):
    scores = [x["correct"] for x in past if x["correct"] is not None]
    if not scores:
        return "standard"
    if not scores[-1]:
        return "supported"
    return "challenge" if scores[-2:] == [True, True] else "standard"


def candidate(item, form, genre, level):
    line = item["text"]
    terms = list(
        dict.fromkeys(
            w.casefold()
            for w in re.findall(r"\b[A-Za-z]{3,}\b", line)
            if w.lower()
            not in {
                "the",
                "and",
                "for",
                "are",
                "that",
                "from",
                "with",
                "this",
                "was",
                "not",
            }
        )
    )
    if len(terms) < 2:
        return None
    terms.sort(key=lambda x: -len(x))
    concept = terms[0]
    key = terms[-1] if level == "supported" else terms[1]
    prompt = re.sub(r"\b" + re.escape(key) + r"\b", "____", line, flags=re.IGNORECASE)
    if prompt.count("____") != 1:
        return None
    options = []
    if form == "choice":
        options = sorted(
            {key, *[x for x in terms if x != key][:3]}, key=lambda x: digest([line, x])
        )
        if len(options) < 2:
            return None
    policy = POLICIES[genre][0] if genre in POLICIES else "Explain the main idea"
    if form == "describe":
        prompt = (
            f"{policy}. Explain how {concept} relates to {terms[1]} in your own words."
        )
    else:
        prompt = "Restore the exact missing word · " + prompt
    return {
        "id": digest([item["stamp"], prompt.casefold(), form]),
        "ref": item["ref"],
        "unit": item["unit"],
        "location": item["location"],
        "block": item["block"],
        "form": form,
        "concept": concept,
        "difficulty": level,
        "prompt": prompt,
        "options": options,
        "key": key,
        "evidence": line,
        "genre": genre,
        "rubric": "State the relation, cite the passage and explain its significance."
        if form == "describe"
        else "Exact word, ignoring case and outer spaces.",
        "validated": True,
    }


def validate(item, c):
    if c is None or c != candidate(item, c["form"], c["genre"], c["difficulty"]):
        raise ValueError("Invalid source or answer")


def score(c, response, method):
    if method == "skip":
        return None, "Skipped. No inference."
    if not response.strip():
        raise Rejection(422, "empty", "Enter an answer or skip.")
    if c["form"] == "describe":
        return None, "Needs review. " + c["rubric"]
    correct = response.strip().casefold() == c["key"]
    return correct, (
        "Correct. " if correct else "Compare your answer with the original. "
    ) + f"The exact word is {c['key']}."


def review(db, owner, book, q):
    items = facts(db, owner, book, q)
    past = history(db, owner, book, q, items)
    progress = count(db, owner, book, q, items)
    level = difficulty(past)
    genre = (
        db.scalar(
            select(insights.c.settings).where(
                insights.c.book == book, insights.c.owner == owner
            )
        )
        or {}
    )
    genre = genre.get("override") or "General"
    form = (
        q.form
        or {"supported": "choice", "standard": "short", "challenge": "describe"}[level]
    )
    missed = {r["concept"] for r in past if r["correct"] is False}
    seen = {r["id"] for r in past}
    question = None
    if q.focus:
        if not any(r["ref"] == q.focus and r["correct"] is False for r in past):
            raise Rejection(409, "focus", "Recheck the evidence.")
        items = [x for x in items if x["ref"] == q.focus]
    if progress >= q.interval:
        for item in sorted(
            items,
            key=lambda v: (
                not any(w in v["text"].casefold() for w in missed),
                v["unit"],
            ),
        ):
            c = candidate(item, form, genre, level)
            if q.focus and c:
                c["id"] = digest([c["id"], q.focus, "retest"])
            if not c or c["id"] in seen:
                continue
            if q.focus:
                validate(item, c | {"id": candidate(item, form, genre, level)["id"]})
            else:
                validate(item, c)
            if (
                sum(r["form"] == form and r["basis"] == q.basis for r in past)
                >= progress // q.interval
                and not q.focus
            ):
                break
            question = c
            break
    return question, {
        "history": past,
        "eligible": progress,
        "level": level,
        "question": {k: v for k, v in question.items() if k not in ("key", "evidence")}
        if question
        else None,
    }


@router.post("/quiz")
def preview(book: UUID, q: Checkpoint, user: Principal, db: DB):
    return review(db, user[0].id, book, q)[1]


@router.post("/quiz/answer")
def submit(book: UUID, q: Response, user: Principal, db: DB):
    owner = user[0].id
    lock(db, owner)
    c, status = review(db, owner, book, q)
    if not q.confirmed:
        raise Rejection(422, "confirm", "Confirm the response.")
    for past in status["history"]:
        if (
            past["id"] == q.question
            and past["response"] == q.response
            and past["method"] == q.method
        ):
            return status
    if not c or c["id"] != q.question:
        raise Rejection(409, "changed", "Refresh the checkpoint.")
    correct, feedback = score(c, q.response, q.method)
    result = c | {
        "correct": correct,
        "feedback": feedback,
        "method": q.method,
        "response": q.response,
        "basis": q.basis,
        "interval": q.interval,
    }
    db.execute(
        attempts.insert().values(
            owner=owner,
            book=book,
            document=q.document,
            stamp=q.stamp,
            question=c["id"],
            result=result,
        )
    )
    return review(db, owner, book, q)[1]
