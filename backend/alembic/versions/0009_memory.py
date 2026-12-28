import sqlalchemy as sa
from alembic import op

from backend.memory_schema import table

revision = "0009_memory"
down_revision = "0008_quiz"


def upgrade(*, target, role):
    meta = sa.MetaData()
    for k, o in [("library_books", "owner_id"), ("documents", "owner")]:
        sa.Table(k, meta, sa.Column(o, sa.Uuid), sa.Column("id", sa.Uuid))
    table(meta).create(op.get_bind())
    name = op.get_bind().dialect.identifier_preparer.quote_identifier(role)
    op.execute(f"GRANT SELECT,INSERT ON review_events TO {name}")


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable only")
    op.drop_table("review_events")
