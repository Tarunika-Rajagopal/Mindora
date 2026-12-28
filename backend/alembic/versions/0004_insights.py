import sqlalchemy as sa
from alembic import op

from backend.insights.schema import tables

revision = "0004_insights"
down_revision = "0003_documents"


def upgrade(*, target, role):
    meta = sa.MetaData()
    sa.Table(
        "library_books", meta, sa.Column("id", sa.Uuid), sa.Column("owner_id", sa.Uuid)
    )
    bind = op.get_bind()
    for table in tables(meta):
        table.create(bind)
    name = bind.dialect.identifier_preparer.quote_identifier(role)
    op.execute(
        f"GRANT SELECT,INSERT,UPDATE(settings,fingerprint,result,updated) ON book_insights TO {name}"
    )
    op.execute(
        f"GRANT SELECT,INSERT,UPDATE(state,receipt,updated) ON insight_usage TO {name}"
    )


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable database only")
    op.drop_table("insight_usage")
    op.drop_table("book_insights")
