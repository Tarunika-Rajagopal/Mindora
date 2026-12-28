"""Private originals, jobs, evidence and independent financial audit."""

import sqlalchemy as sa
from alembic import op

from backend.ingestion.schema_v1 import tables

revision = "0003_documents"
down_revision = "0002_library"


def upgrade(*, target, role):
    op.create_unique_constraint(
        "book_owner_identity", "library_books", ["owner_id", "id"]
    )
    bind = op.get_bind()
    meta = sa.MetaData()
    sa.Table(
        "library_books", meta, sa.Column("id", sa.Uuid), sa.Column("owner_id", sa.Uuid)
    )
    for t in tables(meta):
        t.create(bind)
    grantee = bind.dialect.identifier_preparer.quote_identifier(role)
    op.execute(
        f"GRANT SELECT, INSERT, DELETE, UPDATE(state,started,attempt,report,issue) ON documents TO {grantee}"
    )
    op.execute(
        f"GRANT SELECT, INSERT, UPDATE(job,status,confirmed,calls) ON parse_usage TO {grantee}"
    )


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable database only")
    op.drop_table("parse_usage")
    op.drop_table("documents")
    op.drop_constraint("book_owner_identity", "library_books", type_="unique")
