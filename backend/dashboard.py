from datetime import UTC, datetime
from uuid import UUID

from fastapi import APIRouter
from pydantic import Field
from sqlalchemy import func, select

from backend.contracts import Rejection
from backend.learning import learning
from backend.memory import project
from backend.models import annotations, quiz_attempts, study_sessions, teachbacks
from backend.planner.api import latest
from backend.quiz import Scope
from backend.reading.api import library, lock, open_file, status
from backend.reading.domain import Input
from backend.recovery import eligibility, journey
from backend.routes import DB, Principal
from backend.study import history, intervals

router = APIRouter(prefix="/api/v1")


class Selection(Input):
    books: list[UUID] = Field(max_length=50)


def totals(claims):
    return {
        "days": len({c["day"] for c in claims}),
        "seconds": sum(c["duration"] for c in claims),
    }


def summary(db, user, book, slots, now):
    owner = user[0].id
    b, edition = library(db, owner, book)
    info = status(db, owner, book)
    state = eligibility(info, journey(db, owner, book), now.date())

    def scoped(t):
        return (t.c.owner == owner) & (t.c.book == book)

    times = [
        history(r, now.timestamp())
        for r in db.execute(select(study_sessions).where(scoped(study_sessions)))
    ]
    sessions = [
        {"state": t[-1][0], "activeSeconds": intervals(t, now.timestamp())["active"]}
        for t in times
    ]
    kind = annotations.c.anchor["kind"].astext
    notes = dict(
        db.execute(
            select(kind, func.count()).where(scoped(annotations)).group_by(kind)
        ).all()
    )

    def log(t, fields):
        return [
            {"at": at, **{k: r.get(k) for k in fields}}
            for at, r in db.execute(
                select(t.c.at, t.c.result).where(scoped(t)).order_by(t.c.at.desc())
            )
        ]

    quiz = log(quiz_attempts, ["correct", "form", "method"])
    practice = log(teachbacks, ["recall", "application", "final"])
    cards = []
    for s in info["sources"]:
        if not s["coverage"]["unique"]:
            continue
        doc = s["id"]
        try:
            q = Scope(
                document=doc,
                edition=edition,
                stamp=open_file(book, doc, user, db)["stamp"],
            )
            concepts = learning(book, q, user, db)["concepts"]
            cards.extend(project(db, owner, book, q, concepts, now))
        except Rejection:
            s["unavailable"] = True
    stats = totals(info["claims"])
    cue = (
        "Journey " + state["state"]
        if state["state"] != "active"
        else "A recap is ready when you want to return."
        if state["offer"]
        else "Keep going at your own pace."
        if stats["days"]
        else "Start with a page when ready."
    )
    return {
        "id": book,
        "title": b.title,
        "gapDays": state.pop("days"),
        **state,
        **stats,
        "message": cue,
        "physical": info["physical"],
        "documents": info["sources"],
        "planned": [s for s in slots if s["book"] == str(book)],
        "sessions": sessions,
        "completed": sum(t["state"] == "ended" for t in sessions),
        "notes": notes,
        "quiz": quiz,
        "practice": practice,
        "concepts": [
            {
                "term": c["term"],
                "status": c["status"],
                "estimate": c["estimate"],
                "due": c["due"],
                "ready": bool(c["due"] and c["due"] <= now),
            }
            for c in cards
        ],
    }


@router.post("/dashboard")
def dashboard(q: Selection, user: Principal, db: DB) -> dict:
    owner = user[0].id
    lock(db, owner)
    plan = latest(db, owner)
    now = datetime.now(UTC)
    return {
        "asOf": now,
        "books": [
            summary(db, user, b, plan.result["slots"] if plan else [], now)
            for b in dict.fromkeys(q.books)
        ],
    }
