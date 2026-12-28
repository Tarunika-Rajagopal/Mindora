import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def tables(meta):
    c = sa.Column

    def shared():
        return [
            c("owner", sa.Uuid, nullable=False),
            c("book", sa.Uuid, nullable=False),
            c("stamp", sa.String(64), nullable=False),
            c(
                "at",
                sa.DateTime(timezone=True),
                nullable=False,
                server_default=sa.func.now(),
            ),
            sa.ForeignKeyConstraint(
                ["owner", "book"], ["library_books.owner_id", "library_books.id"]
            ),
            sa.CheckConstraint("length(stamp)=64"),
        ]

    pos = sa.Table(
        "reading_positions",
        meta,
        *shared(),
        c("document", sa.Uuid, primary_key=True),
        c("unit", sa.Integer, nullable=False),
        c("block", sa.Integer, nullable=False),
        c("revision", sa.Integer, nullable=False),
        sa.CheckConstraint("unit between 1 and 32 and block>=0 and revision>0"),
        sa.ForeignKeyConstraint(
            ["owner", "document"],
            ["documents.owner", "documents.id"],
            ondelete="CASCADE",
        ),
    )
    events = sa.Table(
        "reading_events",
        meta,
        *shared(),
        c("id", sa.Uuid, primary_key=True),
        c("document", sa.Uuid),
        c("first", sa.Integer, nullable=False),
        c("last", sa.Integer, nullable=False),
        c("payload", JSONB, nullable=False),
        c("undo", sa.Uuid, unique=True),
        sa.CheckConstraint(
            "first>=1 and last>=first and last<=100000 and id is distinct from undo"
        ),
        sa.UniqueConstraint("owner", "book", "id"),
        sa.ForeignKeyConstraint(
            ["owner", "book", "undo"],
            ["reading_events.owner", "reading_events.book", "reading_events.id"],
        ),
        sa.Index("reader_order", "owner", "book", "at"),
    )
    return pos, events
