import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def tables(meta):
    c = sa.Column
    versions = sa.Table(
        "plan_versions",
        meta,
        c("id", sa.Uuid, primary_key=True),
        c("owner", sa.Uuid, sa.ForeignKey("users.id"), nullable=False),
        c("sequence", sa.Integer, nullable=False),
        c("previous", sa.Uuid),
        c("start", sa.Date, nullable=False),
        c(
            "created",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        c("inputs", JSONB, nullable=False),
        c("result", JSONB, nullable=False),
        sa.UniqueConstraint("owner", "id"),
        sa.UniqueConstraint("owner", "sequence"),
        sa.UniqueConstraint("owner", "previous"),
        sa.ForeignKeyConstraint(
            ["owner", "previous"], ["plan_versions.owner", "plan_versions.id"]
        ),
        sa.CheckConstraint(
            "sequence>0 AND ((sequence=1)=(previous IS NULL)) AND previous IS DISTINCT FROM id"
        ),
        sa.CheckConstraint(
            "result->>'status'='feasible' AND result->>'validated'='true' AND jsonb_array_length(result->'slots')<=2928"
        ),
    )
    members = sa.Table(
        "plan_books",
        meta,
        c("owner", sa.Uuid, nullable=False),
        c("version", sa.Uuid, primary_key=True),
        c("book", sa.Uuid, primary_key=True),
        c("first", sa.Date, nullable=False),
        c("last", sa.Date, nullable=False),
        c("remaining", sa.Integer, nullable=False),
        c("seconds", sa.Integer, nullable=False),
        sa.ForeignKeyConstraint(
            ["owner", "book"], ["library_books.owner_id", "library_books.id"]
        ),
        sa.ForeignKeyConstraint(
            ["owner", "version"], ["plan_versions.owner", "plan_versions.id"]
        ),
        sa.CheckConstraint("first<=last AND remaining>=0 AND seconds>0"),
    )
    return versions, members
