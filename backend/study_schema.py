import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def tables(meta):
    c = sa.Column

    def shared():
        return [
            c("id", sa.Uuid, primary_key=True),
            c("owner", sa.Uuid, nullable=False),
            c("book", sa.Uuid, nullable=False),
            c("revision", sa.Integer, nullable=False),
            sa.CheckConstraint("revision>0"),
            sa.ForeignKeyConstraint(
                ["owner", "book"], ["library_books.owner_id", "library_books.id"]
            ),
            c(
                "created",
                sa.DateTime(timezone=True),
                nullable=False,
                server_default=sa.func.clock_timestamp(),
            ),
            c(
                "updated",
                sa.DateTime(timezone=True),
                nullable=False,
                server_default=sa.func.clock_timestamp(),
            ),
        ]

    s = sa.Table(
        "study_sessions",
        meta,
        *shared(),
        c("mode", sa.String(8), nullable=False),
        c("state", sa.String(12), nullable=False),
        c("timeline", JSONB, nullable=False),
        sa.UniqueConstraint("owner", "book", "id"),
        sa.CheckConstraint(
            "mode in ('physical','digital') and state in ('active','paused','ended','cancelled')"
        ),
        sa.Index(
            "one_live_session",
            "owner",
            unique=True,
            postgresql_where=sa.text("state='active'"),
        ),
    )
    n = sa.Table(
        "annotations",
        meta,
        *shared(),
        c("session", sa.Uuid),
        sa.ForeignKeyConstraint(
            ["owner", "book", "session"],
            ["study_sessions.owner", "study_sessions.book", "study_sessions.id"],
        ),
        c("anchor", JSONB, nullable=False),
        c("body", sa.Text, nullable=False),
        c("concept", sa.String(80), nullable=False),
        sa.CheckConstraint("length(body)<=4000"),
        sa.Index("annotation_book", "owner", "book", "created"),
    )
    return s, n
