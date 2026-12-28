import sqlalchemy as sa
from alembic import op

from backend.gateway_schema import table

revision = "0012_gateway"
down_revision = "0011_practice"


def upgrade(*, target, role):
    meta = sa.MetaData()
    sa.Table("users", meta, sa.Column("id", sa.Uuid))
    table(meta).create(op.get_bind())
    name = op.get_bind().dialect.identifier_preparer.quote_identifier(role)
    op.execute(f"GRANT SELECT,INSERT ON workflow_audit TO {name}")


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable only")
    op.drop_table("workflow_audit")
