"""Private edition snapshots. No book contents."""

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB

revision = "0002_library"
down_revision = "0001_identity"


def upgrade(*, target, role):
    op.create_table(
        "library_books",
        sa.Column("id", sa.Uuid, primary_key=True),
        sa.Column(
            "owner_id",
            sa.Uuid,
            sa.ForeignKey("users.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("title", sa.String(240), nullable=False),
        sa.Column("origin", sa.String(16), nullable=False),
        sa.Column("record", sa.String(20)),
        sa.Column("isbn", sa.String(13)),
        sa.Column("pages", sa.Integer),
        sa.Column("details", JSONB, nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.UniqueConstraint("owner_id", "isbn", name="owner_isbn"),
        sa.UniqueConstraint("owner_id", "origin", "record", name="owner_record"),
        sa.CheckConstraint(
            "origin='manual' AND record IS NULL OR origin='openlibrary' AND record IS NOT NULL AND record ~ '^OL[0-9]{1,15}M$'",
            name="source_identity",
        ),
        sa.CheckConstraint(
            "isbn IS NULL OR isbn ~ '^97[89][0-9]{10}$'", name="isbn_shape"
        ),
        sa.CheckConstraint("pages BETWEEN 1 AND 100000", name="page_bound"),
        sa.CheckConstraint(
            "length(btrim(title))>0 AND jsonb_typeof(details)='object'",
            name="book_data",
        ),
    )
    op.create_index("library_order", "library_books", ["owner_id", "created_at", "id"])
    grantee = op.get_bind().dialect.identifier_preparer.quote_identifier(role)
    op.execute(f"GRANT SELECT, INSERT ON library_books TO {grantee}")


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable target only")
    op.drop_table("library_books")
