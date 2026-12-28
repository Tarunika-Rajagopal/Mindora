"""One local worker per private installation. Jobs are durable PostgreSQL rows."""

from datetime import UTC, datetime, timedelta
from hashlib import sha256
from time import sleep

from sqlalchemy import select, update

from backend.config import Settings
from backend.database import pool
from backend.ingestion.quality import Invalid, require
from backend.ingestion.sandbox import run
from backend.models import LibraryBook
from backend.models import documents as d


def recover(conn):
    expired = datetime.now(UTC) - timedelta(minutes=4)
    conn.execute(
        update(d)
        .where(d.c.state == "running", d.c.started < expired)
        .values(state="failed", issue="Interrupted processing. Retry locally.")
    )


def work(engine, extract=run):
    with engine.begin() as conn:
        recover(conn)
        job = conn.execute(
            select(d)
            .where(d.c.state == "queued")
            .order_by(d.c.created)
            .limit(1)
            .with_for_update(skip_locked=True)
        ).first()
        if not job:
            return False
        conn.execute(
            update(d)
            .where(d.c.id == job.id)
            .values(state="running", attempt=job.attempt + 1, started=datetime.now(UTC))
        )
        title, pages = conn.execute(
            select(LibraryBook.title, LibraryBook.pages).where(
                LibraryBook.id == job.book, LibraryBook.owner_id == job.owner
            )
        ).one()
    try:
        require(sha256(job.original).hexdigest() == job.checksum, "Checksum mismatch.")
        report = extract(job.original, job.kind)
        report.update(
            permission="local", source_sha256=job.checksum, version=job.version
        )
        source = report["metadata"].get("title", "").strip()
        state = "review" if any(u["warnings"] for u in report["units"]) else "complete"
        if (
            source
            and source.casefold() != title.strip().casefold()
            or job.kind == "pdf"
            and pages
            and pages != report["expected"]
        ):
            state = "confirm"
            report["declared_pages"] = pages
        values = {"state": state, "report": report}
    except Invalid as exc:
        values = {"state": "failed", "issue": str(exc)}
    except Exception:  # noqa: BLE001 - isolate one failed job without logging document text
        values = {
            "state": "failed",
            "issue": "Local extraction failed. Check the file or retry.",
        }
    with engine.begin() as conn:
        conn.execute(
            update(d)
            .where(
                d.c.id == job.id, d.c.state == "running", d.c.attempt == job.attempt + 1
            )
            .values(**values)
        )
    return True


if __name__ == "__main__":
    engine = pool(Settings.load().url())
    while True:
        if not work(engine):
            sleep(1)
