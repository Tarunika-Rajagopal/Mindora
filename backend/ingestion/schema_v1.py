"""Frozen revision 0003 tables shared with SQLAlchemy metadata."""

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def tables(metadata):
    col = sa.Column
    docs = sa.Table(
        "documents",
        metadata,
        col("id", sa.Uuid, primary_key=True),
        col("owner", sa.Uuid, nullable=False),
        col("book", sa.Uuid, nullable=False),
        col("name", sa.String(120), nullable=False),
        col("kind", sa.String(8), nullable=False),
        col("checksum", sa.String(64), nullable=False),
        col("original", sa.LargeBinary, nullable=False),
        col("size", sa.Integer, nullable=False),
        col(
            "created",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        col("version", sa.Integer, nullable=False, server_default="1"),
        col("state", sa.String(24), nullable=False),
        col("started", sa.DateTime(timezone=True)),
        col("attempt", sa.Integer, nullable=False, server_default="0"),
        col("report", JSONB),
        col("issue", sa.String(200)),
        sa.ForeignKeyConstraint(
            ["owner", "book"],
            ["library_books.owner_id", "library_books.id"],
            ondelete="CASCADE",
        ),
        sa.UniqueConstraint("owner", "book", "checksum"),
        sa.UniqueConstraint("owner", "id"),
        sa.CheckConstraint(
            "size between 1 and 5242880 AND size=octet_length(original) AND checksum=encode(sha256(original),'hex')",
            name="artifact_integrity",
        ),
        sa.CheckConstraint(
            "kind in ('pdf','epub','png','jpeg') and version>0 AND attempt between 0 and 3",
            name="artifact_format",
        ),
        sa.CheckConstraint(
            "state in ('queued','running','failed','cancelled','review','complete','confirm')",
            name="job_state",
        ),
        sa.CheckConstraint(
            "state not in ('complete','review','confirm') OR (report is not null and report ? 'units' and jsonb_array_length(report->'units') between 1 and 32)",
            name="unit_count",
        ),
        sa.Index("queue_order", "state", "created"),
    )
    ledger = sa.Table(
        "parse_usage",
        metadata,
        col("id", sa.Uuid, primary_key=True),
        col("owner", sa.Uuid, nullable=False),
        col("doc", sa.Uuid, nullable=False),
        col("location", sa.Integer, nullable=False),
        col("checksum", sa.String(64), nullable=False),
        col("provider", sa.String(24), nullable=False),
        col(
            "created",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        col("job", sa.String(128)),
        col("status", sa.String(32), nullable=False),
        col("estimated_paise", sa.Integer, nullable=False),
        col("reserved", sa.Integer, nullable=False),
        col("confirmed", sa.Integer),
        col("calls", JSONB, nullable=False),
        sa.UniqueConstraint("owner", "checksum", "location"),
        sa.CheckConstraint(
            "location between 0 and 31 and reserved>0 and (confirmed is null or confirmed between 0 and reserved)",
            name="usage_bounds",
        ),
        sa.CheckConstraint(
            "status in ('reserved','submitted','unknown','received','settled')",
            name="payment_state",
        ),
    )
    return docs, ledger
