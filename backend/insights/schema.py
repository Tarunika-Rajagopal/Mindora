import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def tables(meta):
    c = sa.Column

    def stamp():
        return c(
            "updated",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        )

    snapshot = sa.Table(
        "book_insights",
        meta,
        c("book", sa.Uuid, primary_key=True),
        c("owner", sa.Uuid, nullable=False),
        c("settings", JSONB, nullable=False),
        c("fingerprint", sa.String(64), nullable=False),
        c("result", JSONB, nullable=False),
        stamp(),
        sa.ForeignKeyConstraint(
            ["owner", "book"],
            ["library_books.owner_id", "library_books.id"],
            ondelete="CASCADE",
        ),
    )
    usage = sa.Table(
        "insight_usage",
        meta,
        c("request", sa.Uuid, primary_key=True),
        c("owner", sa.Uuid, nullable=False),
        c("book", sa.Uuid, nullable=False),
        c("fingerprint", sa.String(64), unique=True, nullable=False),
        c("terms", JSONB, nullable=False),
        c("reserved", sa.Integer, nullable=False),
        c("confirmed", sa.Integer),
        c("state", sa.String(20), nullable=False),
        c("receipt", JSONB),
        stamp(),
        sa.CheckConstraint("reserved>0 AND confirmed BETWEEN 0 AND reserved"),
        sa.CheckConstraint(
            "state in ('reserved','submitted','received','unknown','settled','released')"
        ),
    )
    return snapshot, usage
