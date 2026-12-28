from datetime import UTC, datetime
from uuid import UUID
from zoneinfo import ZoneInfo

from fastapi import APIRouter
from fsrs import Card, Rating, Scheduler
from pydantic import Field
from sqlalchemy import select

from backend.contracts import Rejection
from backend.insights.core import digest
from backend.learning import learning
from backend.models import review_events as events
from backend.planner.api import latest
from backend.quiz import Scope
from backend.routes import DB, Principal

router = APIRouter(prefix="/api/v1/reading/{book}/memory")
scheduler = Scheduler(enable_fuzzing=False)
VERSION = "fsrs-6.3.5"


class Window(Scope):
    minutes: int = Field(5, ge=0, le=120, strict=True)


class Review(Window):
    id: UUID
    term: str = Field(min_length=1, max_length=350)
    revision: int = Field(ge=0, strict=True)
    rating: int | None = Field(None, ge=1, le=4, strict=True)
    undo: UUID | None = None


def replay(rows, now):
    removed = {r.evidence["undo"] for r in rows if r.evidence["undo"]}
    active = [r for r in rows if not r.evidence["undo"] and str(r.id) not in removed]
    card = None
    for r in active:
        if not card:
            card = Card(card_id=int(digest([r.stamp, r.term])[:12], 16), due=r.at)
        card, _ = scheduler.review_card(
            card, Rating(r.evidence["rating"]), r.at.astimezone(UTC)
        )
    return {
        "revision": len(rows),
        "last": str(active[-1].id) if active else None,
        "reviews": len(active),
        "failures": sum(r.evidence["rating"] == 1 for r in active),
        "success": next(
            (r.at.isoformat() for r in reversed(active) if r.evidence["rating"] >= 3),
            None,
        ),
        "card": card.to_dict() if card else None,
        "due": card.due if card else None,
        "estimate": round(scheduler.get_card_retrievability(card, now), 3)
        if card
        else None,
    }


def budget(plan, now, minutes):
    if not plan:
        return minutes
    day = now.astimezone(ZoneInfo(plan.inputs["timezone"])).date().isoformat()
    cap = plan.result["capacity"].get(day)
    if cap is None:
        return minutes
    used = sum(
        s["reading"] + s["assessment"] + s["revision"]
        for s in plan.result["slots"]
        if s["day"] == day
    )
    return max(0, min(minutes, (cap - used) // 60))


def queue(cards, minutes, now):
    ready = [x for x in cards if x["due"] is None or x["due"] <= now]
    ready.sort(key=lambda x: (-x["priority"], x["due"] or now, x["term"]))
    return [x["term"] for x in ready[: minutes // 2]]


def project(db, owner, book, q, concepts, now):
    rows = db.execute(
        select(events)
        .where(
            events.c.owner == owner,
            events.c.book == book,
            events.c.document == q.document,
            events.c.stamp == q.stamp,
        )
        .order_by(events.c.at, events.c.id)
    ).all()
    cards = []
    for c in concepts:
        term = c["term"]
        r = replay(
            [
                e
                for e in rows
                if e.term == term and e.evidence["ref"] == c["source"]["ref"]
            ],
            now,
        )
        priority = 2 * len(c["misses"]) + r["failures"] + (1 if r["last"] else 0)
        cards.append(
            r
            | {
                "priority": priority,
                "term": term,
                "quiz": c["ids"],
                "source": c["source"],
                "status": c["status"],
            }
        )
    return cards


@router.post("")
def memory(book: UUID, q: Window, user: Principal, db: DB):
    owner = user[0].id
    concepts = learning(book, q, user, db)["concepts"]
    now = datetime.now(UTC)
    minutes = budget(latest(db, owner), now, q.minutes)
    cards = project(db, owner, book, q, concepts, now)
    return {
        "cards": cards,
        "minutes": minutes,
        "queue": queue(cards, minutes, now),
        "model": VERSION,
    }


@router.post("/rate")
def rate(book: UUID, q: Review, user: Principal, db: DB):
    owner = user[0].id
    result = memory(book, q, user, db)
    prev = next((c for c in result["cards"] if c["term"] == q.term), None)
    if not prev or (q.rating is None) == (q.undo is None):
        raise Rejection(
            422, "review", "Select a current concept and one rating or correction."
        )
    payload = q.model_dump(mode="json")
    existing = db.execute(select(events).where(events.c.id == q.id)).first()
    if (
        existing
        and existing.owner == owner
        and existing.book == book
        and existing.evidence["request"] == payload
    ):
        return result
    if (
        existing
        or prev["revision"] != q.revision
        or q.undo
        and str(q.undo) != prev["last"]
    ):
        raise Rejection(409, "stale", "Refresh the review queue.")
    now = datetime.now(UTC)
    before = prev["card"]
    if q.rating:
        card = (
            Card.from_dict(before)
            if before
            else Card(card_id=int(digest([q.stamp, q.term])[:12], 16), due=now)
        )
        after = scheduler.review_card(card, Rating(q.rating), now)[0].to_dict()
    else:
        after = db.scalar(
            select(events.c.evidence).where(
                events.c.owner == owner, events.c.book == book, events.c.id == q.undo
            )
        )["before"]
    evidence = {
        "rating": q.rating,
        "undo": str(q.undo) if q.undo else None,
        "before": before,
        "after": after,
        "version": VERSION,
        "parameters": scheduler.to_dict(),
        "request": payload,
        "ref": prev["source"]["ref"],
        "quiz": prev["quiz"],
    }
    db.execute(
        events.insert().values(
            owner=owner,
            book=book,
            document=q.document,
            stamp=q.stamp,
            term=q.term,
            id=q.id,
            at=now,
            evidence=evidence,
        )
    )
    return memory(book, q, user, db)
