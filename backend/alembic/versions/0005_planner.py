import sqlalchemy as sa
from alembic import op

from backend.planner.schema import tables

revision = "0005_planner"
down_revision = "0004_insights"


def upgrade(*, target, role):
    meta = sa.MetaData()
    sa.Table("users", meta, sa.Column("id", sa.Uuid))
    sa.Table(
        "library_books", meta, sa.Column("id", sa.Uuid), sa.Column("owner_id", sa.Uuid)
    )
    bind = op.get_bind()
    name = bind.dialect.identifier_preparer.quote_identifier(role)
    for table in tables(meta):
        table.create(bind)
        op.execute(f"GRANT SELECT, INSERT ON {table.name} TO {name}")


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable database only")
    op.drop_table("plan_books")
    op.drop_table("plan_versions")
