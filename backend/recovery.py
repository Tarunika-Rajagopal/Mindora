"""Voluntary, read-only recovery from confirmed activity."""

from datetime import UTC, datetime
from uuid import UUID

from fastapi import APIRouter
from sqlalchemy import select

from backend.contracts import Rejection
from backend.learning import learning
from backend.memory import project
from backend.models import annotations, plan_books, plans
from backend.quiz import Scope
from backend.reading.api import lock, open_file, status
from backend.routes import DB, Principal

router = APIRouter(prefix="/api/v1/reading/{book}")


def journey(db, owner, book):
    data = db.scalar(
        select(plans.c.inputs)
        .join(plan_books, plans.c.id == plan_books.c.version)
        .where(
            plans.c.owner == owner,
            plan_books.c.owner == owner,
            plan_books.c.book == book,
        )
        .order_by(plans.c.sequence.desc())
        .limit(1)
    )
    return next(
        (g["state"] for g in (data or {}).get("books", []) if g["book"] == str(book)),
        "active",
    )


def eligibility(info, state, today):
    if any(
        c["remaining"] == 0
        for c in [info["physical"], *[s["coverage"] for s in info["sources"]]]
    ):
        state = "completed"
    days = [datetime.fromisoformat(str(r["day"])).date() for r in info["claims"]]
    gap = max(0, (today - max(days)).days) if days else None
    return {
        "state": state,
        "days": gap,
        "offer": bool(state == "active" and gap and gap >= 7),
    }


@router.get("/recovery")
def recovery(book: UUID, user: Principal, db: DB) -> dict:
    owner = user[0].id
    lock(db, owner)
    info = status(db, owner, book)
    now = datetime.now(UTC)
    r = eligibility(info, journey(db, owner, book), now.date())
    if not r["offer"]:
        return r
    event = max(info["claims"], key=lambda x: (x["day"], x["at"]))
    doc = event["document"]
    result = r | {
        "document": doc,
        "position": event["last"],
        "recap": [],
        "notes": [],
        "plan": bool(info["target"]),
        "review": None,
    }
    if not doc:
        return result
    if not any(s["id"] == doc for s in info["sources"]):
        return r | {"offer": False, "state": "source unavailable"}
    try:
        place = open_file(book, doc, user, db)
        result["position"] = place["unit"]
        q = Scope(edition=info["edition"], document=doc, stamp=place["stamp"])
        report = learning(book, q, user, db)
    except Rejection:
        return r | {"offer": False, "state": "source unavailable"}
    cards = project(db, owner, book, q, report["concepts"], now)
    cards.sort(
        key=lambda c: (
            c["status"] not in {"possible gap", "inconsistent", "repeated errors"},
            c["estimate"] if c["estimate"] is not None else 2,
            -c["source"]["unit"],
        )
    )
    if cards:
        result["review"] = {k: cards[0][k] for k in ("term", "estimate", "status")}
    for item in [*[c["source"] for c in cards], *report["recap"]]:
        if item not in result["recap"]:
            result["recap"].append(item)
        if len(result["recap"]) == 3:
            break
    for row in db.execute(
        select(annotations)
        .where(annotations.c.owner == owner, annotations.c.book == book)
        .order_by(annotations.c.created.desc())
        .limit(500)
    ):
        a = row.anchor
        if any(
            all(a[k] == s[k] for k in ("document", "edition", "stamp", "unit", "block"))
            for s in result["recap"]
        ):
            result["notes"].append(
                {"kind": a["kind"], "unit": a["unit"], "id": str(row.id)}
            )
            if len(result["notes"]) == 5:
                break
    return result
