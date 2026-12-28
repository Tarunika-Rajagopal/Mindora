import sqlalchemy as sa
from alembic import op

from backend.reading.schema import tables

revision = "0006_reading"
down_revision = "0005_planner"


def upgrade(*, target, role):
    meta = sa.MetaData()
    for name, owner in (("library_books", "owner_id"), ("documents", "owner")):
        sa.Table(name, meta, sa.Column("id", sa.Uuid), sa.Column(owner, sa.Uuid))
    bind = op.get_bind()
    for table in tables(meta):
        table.create(bind)
    name = bind.dialect.identifier_preparer.quote_identifier(role)
    op.execute(f"GRANT SELECT, INSERT ON reading_events TO {name}")
    op.execute(
        f"GRANT SELECT, INSERT, UPDATE(unit,block,revision,stamp,at) ON reading_positions TO {name}"
    )


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable only")
    op.drop_table("reading_positions")
    op.drop_table("reading_events")
