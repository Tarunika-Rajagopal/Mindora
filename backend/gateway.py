"""Explicit workflow intent. Only a verified workflow can refresh a graph."""

from datetime import timedelta
from time import monotonic
from typing import Literal
from uuid import UUID

from fastapi import APIRouter, Response
from pydantic import Field
from sqlalchemy import func, select

from backend.contracts import Rejection
from backend.graph import graph
from backend.insights.core import digest
from backend.memory import Window, memory
from backend.models import workflow_audit as audit
from backend.quiz import Checkpoint, Scope, facts, preview
from backend.reading.api import lock
from backend.reading.domain import Stamp
from backend.recovery import recovery
from backend.routes import DB, Principal
from backend.transport import snapshot

router = APIRouter(prefix="/api/v1/reading/{book}")


class Intent(Scope):
    id: UUID
    action: Literal["recommend", "graph", "quiz", "review"] = "recommend"
    proposal: str = Field("", max_length=96)
    ref: Stamp | None = None


def dispatch(book, q, user, db, stats):
    base = Scope(**q.model_dump(include={"document", "stamp", "edition"}))
    items = facts(db, user[0].id, book, base)
    if not items or q.ref and not any(i["ref"] == q.ref for i in items):
        raise Rejection(409, "evidence", "Refresh source.")
    stats["evidence"] = True
    if q.proposal and (q.proposal not in ("quiz", "review") or not q.ref):
        raise Rejection(403, "proposal", "Unsupported proposal.")
    if q.proposal and q.action != "recommend":
        raise Rejection(403, "intent", "No implicit writes.")
    r = recovery(book, user, db)
    if r["state"] in ("paused", "discontinued"):
        raise Rejection(409, "inactive", "Journey inactive.")
    if q.action == "graph":
        graph(book, base, user, db)
        return "graph", "Graph refreshed. Open Personal knowledge graph."
    params = base.model_dump()
    queue = memory(book, Window(**params), user, db)["queue"]
    ready = preview(book, Checkpoint(**params), user, db).get("question")
    if q.action == "recommend" and r["offer"]:
        return "recovery", "Resume from the saved position using the recovery panel."
    if (
        q.action == "review"
        or q.action == "recommend"
        and queue
        and (q.proposal != "quiz" or not ready)
    ):
        if not queue:
            raise Rejection(409, "queue", "No review available.")
        return "review", "Open the memory review queue for the next scheduled concept."
    if ready:
        return "quiz", "A reading checkpoint is available."
    if q.action == "quiz":
        raise Rejection(409, "interval", "No checkpoint yet.")
    return "reading", "Continue reading at your own pace."


@router.post("/workflow")
def workflow(
    book: UUID, q: Intent, user: Principal, db: DB, response: Response
) -> dict:
    start = monotonic()
    owner = user[0].id
    lock(db, owner)
    signature = digest([book, q.model_dump(mode="json")])
    previous = db.execute(
        select(audit).where(audit.c.owner == owner, audit.c.id == q.id)
    ).first()
    if previous:
        if previous.signature != signature:
            raise Rejection(409, "changed", "Choose a new workflow ID.")
        response.status_code = previous.receipt["code"]
        return previous.receipt | {"replay": True}
    if (
        db.scalar(
            select(func.count())
            .select_from(audit)
            .where(
                audit.c.owner == owner, audit.c.at > func.now() - timedelta(minutes=1)
            )
        )
        >= 30
    ):
        raise Rejection(429, "limit", "Wait before requesting another workflow.")
    stats = {
        "id": str(q.id),
        "trigger": q.action,
        "proposal": bool(q.proposal),
        "evidence": False,
        "provider_calls": 0,
        "estimated_cost": 0,
        "observed_cost": 0,
        "retries": 0,
        "fallback": None,
        "code": 200,
        "decision": "accepted",
        "error": None,
    }
    for attempt in range(2):
        try:
            with db.begin_nested():
                module, reason = dispatch(book, q, user, db, stats)
            stats.update(module=module, reason=reason)
            break
        except Rejection as exc:
            stats.update(
                code=exc.status,
                decision="denied",
                module="policy",
                error=exc.code,
                reason="Request not eligible. Check the source, journey and action.",
            )
            break
        except (TimeoutError, ConnectionError):
            if not attempt:
                stats["retries"] = 1
                continue
            stats.update(
                decision="fallback",
                module="reading",
                fallback="local service unavailable",
                error="timeout",
                reason="Continue reading and try later.",
            )
    stats["latency_ms"] = round((monotonic() - start) * 1000)
    db.execute(
        audit.insert().values(owner=owner, id=q.id, signature=signature, receipt=stats)
    )
    response.status_code = stats["code"]
    return stats


@router.get("/workflow/health")
def health(book: UUID, user: Principal, db: DB) -> dict:
    from backend.reading.api import library

    library(db, user[0].id, book)
    return {
        "transport": {
            k: v["status"] for k, v in snapshot().items() if not v["fixture"]
        },
        "externalActions": False,
    }
