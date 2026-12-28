import sqlalchemy as sa
from alembic import op

from backend.study_schema import tables

revision = "0007_study"
down_revision = "0006_reading"


def upgrade(*, target, role):
    meta = sa.MetaData()
    sa.Table(
        "library_books", meta, sa.Column("id", sa.Uuid), sa.Column("owner_id", sa.Uuid)
    )
    for t in tables(meta):
        t.create(op.get_bind())
    name = op.get_bind().dialect.identifier_preparer.quote_identifier(role)
    op.execute(
        f"GRANT SELECT,INSERT,UPDATE(state,timeline,updated,revision) ON study_sessions TO {name}"
    )
    op.execute(
        f"GRANT SELECT,INSERT,DELETE,UPDATE(body,concept,updated,revision) ON annotations TO {name}"
    )


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Disposable only")
    op.drop_table("annotations")
    op.drop_table("study_sessions")
