import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def table(meta):
    c = sa.Column
    return sa.Table(
        "review_events",
        meta,
        c("owner", sa.Uuid, primary_key=True),
        c("book", sa.Uuid, primary_key=True),
        c("document", sa.Uuid, primary_key=True),
        c("stamp", sa.String(64), nullable=False),
        c(
            "at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.clock_timestamp(),
        ),
        sa.ForeignKeyConstraint(
            ["owner", "book"], ["library_books.owner_id", "library_books.id"]
        ),
        sa.ForeignKeyConstraint(
            ["owner", "document"],
            ["documents.owner", "documents.id"],
            ondelete="CASCADE",
        ),
        c("id", sa.Uuid, primary_key=True, unique=True),
        c("term", sa.String(350), nullable=False),
        c("evidence", JSONB, nullable=False),
        sa.CheckConstraint("length(stamp)=64 AND evidence ? 'after'"),
    )
