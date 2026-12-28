import sqlalchemy as sa
from alembic import op

from backend.practice_schema import table

revision = "0011_practice"
down_revision = "0010_graph"


def upgrade(*, target, role):
    meta = sa.MetaData()
    for k, o in [("library_books", "owner_id"), ("documents", "owner")]:
        sa.Table(k, meta, sa.Column(o, sa.Uuid), sa.Column("id", sa.Uuid))
    table(meta).create(op.get_bind())
    name = op.get_bind().dialect.identifier_preparer.quote_identifier(role)
    op.execute(f"GRANT SELECT,INSERT ON teachbacks TO {name}")


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable only")
    op.drop_table("teachbacks")
