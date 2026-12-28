import sqlalchemy as sa
from alembic import op

from backend.graph_schema import table

revision = "0010_graph"
down_revision = "0009_memory"


def upgrade(*, target, role):
    meta = sa.MetaData()
    for k, o in [("library_books", "owner_id"), ("documents", "owner")]:
        sa.Table(k, meta, sa.Column(o, sa.Uuid), sa.Column("id", sa.Uuid))
    table(meta).create(op.get_bind())
    name = op.get_bind().dialect.identifier_preparer.quote_identifier(role)
    op.execute(
        f"GRANT SELECT,INSERT,UPDATE(stamp,payload,at) ON knowledge_maps TO {name}"
    )


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable only")
    op.drop_table("knowledge_maps")
