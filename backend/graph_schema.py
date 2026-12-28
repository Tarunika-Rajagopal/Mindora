import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def table(meta):
    c = sa.Column
    return sa.Table(
        "knowledge_maps",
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
        c("payload", JSONB, nullable=False),
        sa.CheckConstraint(
            "length(stamp)=64 AND payload ? 'nodes' AND payload ? 'edges'"
        ),
    )
