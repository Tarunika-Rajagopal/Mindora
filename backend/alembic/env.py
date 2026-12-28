from alembic import context
from sqlalchemy import create_engine, text
from sqlalchemy.pool import NullPool

from backend.localdb import local_url, names
from backend.models import Base

target = context.get_x_argument(as_dictionary=True)["target"]
db, owner, app = names(target)
engine = create_engine(
    local_url(target, owner=True), poolclass=NullPool, hide_parameters=True
)
with engine.begin() as conn:
    identity = conn.execute(
        text("select current_database(),current_user,inet_server_port()")
    ).one()
    if tuple(identity) != (db, owner, 55432):
        raise RuntimeError("Unexpected migration target")
    context.configure(connection=conn, target_metadata=Base.metadata, compare_type=True)
    with context.begin_transaction():
        context.run_migrations(target=target, role=app)
