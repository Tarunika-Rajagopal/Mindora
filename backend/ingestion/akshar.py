"""Single-page Parse only. No automatic transmission or financial retries."""

import base64
import json
import os
import re
from dataclasses import dataclass, field
from time import monotonic, sleep
from uuid import uuid4

from sqlalchemy import func, select, update

from backend.contracts import Rejection
from backend.ingestion.quality import observation, require
from backend.ingestion.sandbox import run
from backend.models import insight_usage
from backend.models import usage as ledger
from backend.transport import channel


@dataclass(frozen=True)
class Policy:
    approved: bool = False
    key: str = field(default="", repr=False)
    stage: int = 0
    group_left: int = 0
    development_left: int = 0
    balance: int = 0
    bound: int = 0

    @classmethod
    def load(cls):
        def amount(k):
            raw = os.getenv("AKSHAR_" + k, "")
            return int(raw) if re.fullmatch("[0-9]{1,7}", raw) else 0

        return cls(
            os.getenv("AKSHAR_SPENDING") == "explicitly-approved",
            os.getenv("SARVAM_API_KEY", "").strip(),
            *(
                amount(k)
                for k in (
                    "STAGE_CAP",
                    "GROUP_LEFT",
                    "DEV_LEFT",
                    "BALANCE",
                    "PAGE_BOUND",
                )
            ),
        )

    def check(self):
        if not self.approved:
            raise Rejection(
                403,
                "budget_disabled",
                "Paid processing is disabled. Local review remains available.",
            )
        if not self.key:
            raise Rejection(503, "unconfigured", "Sarvam credentials unavailable.")
        if self.bound <= 0:
            raise Rejection(
                403, "unbounded", "A verified maximum credit charge is required."
            )
        return min(
            self.stage,
            90,
            self.group_left,
            650,
            self.development_left,
            self.balance - 450,
        )


def reserve(engine, row, index, policy):
    limit = policy.check()
    with engine.begin() as conn:
        conn.execute(select(func.pg_advisory_xact_lock(-404)))
        total = (
            conn.scalar(
                select(func.sum(func.coalesce(ledger.c.confirmed, ledger.c.reserved)))
            )
            or 0
        )
        total += (
            conn.scalar(
                select(
                    func.sum(
                        func.coalesce(
                            insight_usage.c.confirmed, insight_usage.c.reserved
                        )
                    )
                ).where(insight_usage.c.state != "released")
            )
            or 0
        )
        prior = conn.execute(
            select(ledger).where(
                ledger.c.owner == row.owner,
                ledger.c.checksum == row.checksum,
                ledger.c.location == index,
            )
        ).first()
        if prior:
            if (
                prior.doc == row.id
                and prior.job
                and prior.status in ("submitted", "unknown")
                and limit >= total
                and prior.reserved >= policy.bound
                and prior.calls.count("poll") < 5
                and "results" not in prior.calls
            ):
                return prior
            raise Rejection(
                409,
                "duplicate",
                "Existing submission requires reconciliation. No new request made.",
            )
        if total + policy.bound > limit:
            raise Rejection(
                403, "budget", "Insufficient authorized credits or reserve protection."
            )
        return conn.execute(
            ledger.insert()
            .values(
                id=uuid4(),
                owner=row.owner,
                doc=row.id,
                location=index,
                checksum=row.checksum,
                provider="sarvam-parse",
                estimated_paise=50,
                reserved=policy.bound,
                status="reserved",
                calls=[],
            )
            .returning(ledger)
        ).one()


def reconcile(engine, operation, confirmed):
    """Operator only after statement verification. Never release on timeout."""
    with engine.begin() as conn:
        conn.execute(select(func.pg_advisory_xact_lock(-404)))
        record = conn.execute(
            select(ledger).where(ledger.c.id == operation).with_for_update()
        ).one()
        require(
            record.status in ("unknown", "received")
            and type(confirmed) is int
            and 0 <= confirmed <= record.reserved
        )
        conn.execute(
            update(ledger)
            .where(ledger.c.id == operation)
            .values(confirmed=confirmed, status="settled")
        )


def decode(payload):
    require(
        payload.get("status", "completed") == "completed"
        and payload.get("type", "digitise") == "digitise"
    )
    docs = payload["documents"]
    require(len(docs) == 1)
    doc = docs[0]
    require(
        not doc.get("error")
        and doc.get("status")
        not in ("failed", "partially_completed", "rejected", "cancelled")
    )
    require(doc["page_count"] == 1 and not doc["partial"] and len(doc["pages"]) == 1)
    page = doc["pages"][0]
    require(page["page_num"] == 1 and page.get("status") not in ("failed", "rejected"))
    blocks = sorted(page["blocks"], key=lambda b: b["reading_order"])
    require(
        blocks
        and len(blocks) <= 1500
        and [b["reading_order"] for b in blocks] == list(range(1, len(blocks) + 1))
    )
    result = []
    for b in blocks:
        coords = b.get("coordinates", {})
        box = [coords.get(k) for k in ("x1", "y1", "x2", "y2")]
        require(
            all(v is None or type(v) in (int, float) and 0 <= v <= 100000 for v in box)
        )
        result.append(
            {
                "text": b["text"],
                "box": box,
                "layout": clean_label(b.get("layout_tag", "")),
            }
        )
    return observation("parse", "Sarvam Document AI v1", result, provider_page=1)


def clean_label(value):
    return (
        value
        if isinstance(value, str) and re.fullmatch("[a-zA-Z0-9_-]{1,60}", value)
        else "unknown"
    )


def execute(engine, op, policy, content, transport=None, wait=sleep):
    if policy.check() < op.reserved or op.status not in (
        "reserved",
        "unknown",
        "submitted",
    ):
        raise Rejection(
            403, "budget", "Execution is outside the authorized reservation."
        )
    deadline = monotonic() + 60

    def save(**values):
        with engine.begin() as conn:
            conn.execute(update(ledger).where(ledger.c.id == op.id).values(**values))

    def request(kind, path, **kwargs):
        require(monotonic() < deadline)
        with engine.begin() as conn:
            calls = conn.scalar(
                select(ledger.c.calls).where(ledger.c.id == op.id).with_for_update()
            )
            require(calls.count(kind) < {"submit": 1, "poll": 5, "results": 1}[kind])
            conn.execute(
                update(ledger).where(ledger.c.id == op.id).values(calls=calls + [kind])
            )
        with client.stream(
            "POST" if kind == "submit" else "GET", path, **kwargs
        ) as reply:
            require(
                200 <= reply.status_code < 300
                and reply.headers.get("content-encoding", "identity") == "identity"
            )
            body = bytearray()
            for piece in reply.iter_bytes():
                require(monotonic() < deadline)
                require(len(body) + len(piece) <= 1000000)
                body.extend(piece)
            return json.loads(body)

    try:
        with channel(
            "documents",
            base_url="https://api.sarvam.ai/doc-ai/v1/job/",
            headers={"api-subscription-key": policy.key, "Accept-Encoding": "identity"},
            timeout=8,
            trust_env=False,
            follow_redirects=False,
            transport=transport,
        ) as client:
            job = op.job
            if job:
                require(re.fullmatch("[A-Za-z0-9_-]{1,128}", job))
            if not job:
                job = request(
                    "submit",
                    "parse",
                    headers={"Idempotency-Key": str(op.id)},
                    files={"file": ("page.pdf", content, "application/pdf")},
                    data={"output_format": "json"},
                )["job_id"]
                require(re.fullmatch("[A-Za-z0-9_-]{1,128}", job))
                save(job=job, status="submitted")
            for _ in range(5 - op.calls.count("poll")):
                wait(5)
                status = request("poll", job + "/status")["status"]
                if status == "completed":
                    result = request("results", job + "/results")
                    require(result.get("job_id", job) == job)
                    obs = decode(result)
                    save(status="received")
                    return obs
                require(status in ("pending", "running"))
            raise TimeoutError
    except Exception:  # noqa: BLE001 - retain reservation after any ambiguous failure
        save(status="unknown")
        raise Rejection(
            503,
            "provider_review",
            "Processing unresolved. Charge reserved. No automatic resubmission.",
        ) from None


def submit(engine, row, index, consent, policy=None, transport=None, wait=sleep):
    if not consent:
        raise Rejection(
            403, "consent", "External disclosure requires explicit consent."
        )
    unit = row.report["units"][index]
    if (
        row.kind == "epub"
        or unit["quality"] != "review"
        or "visually blank" in unit["warnings"]
    ):
        raise Rejection(
            409, "scope", "Only an unresolved nonblank scan or PDF page can be sent."
        )
    policy = policy or Policy.load()
    policy.check()
    content = base64.b64decode(run(row.original, row.kind, page=index)["pdf"])
    op = reserve(engine, row, index, policy)
    obs = execute(engine, op, policy, content, transport, wait)
    unit["evidence"].append(obs)
    unit["selected"] = len(unit["evidence"]) - 1
    unit["warnings"].append("External transcription requires owner verification")
    return {"state": "review"}
