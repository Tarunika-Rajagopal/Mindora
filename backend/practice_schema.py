import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def table(meta):
    c = sa.Column
    return sa.Table(
        "teachbacks",
        meta,
        c("owner", sa.Uuid, primary_key=True),
        c("book", sa.Uuid, primary_key=True),
        c("question", sa.String(64), primary_key=True),
        c("document", sa.Uuid, nullable=False),
        c("stamp", sa.String(64), nullable=False),
        c("result", JSONB, nullable=False),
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
        sa.CheckConstraint(
            "length(question)=64 AND length(stamp)=64 AND result ? 'response'"
        ),
        sa.Index("practice_history", "owner", "book", "document", "at"),
    )
