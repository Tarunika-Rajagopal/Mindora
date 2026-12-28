from argparse import Namespace
from datetime import UTC, datetime, timedelta
from secrets import token_bytes, token_urlsafe
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import inspect, select, text
from sqlalchemy.exc import IntegrityError, ProgrammingError
from sqlalchemy.orm import Session

from backend.database import pool
from backend.localdb import local_url
from backend.models import LoginSession, User
from backend.security import Security


@pytest.fixture
def database():
    engine = pool(local_url("test"))
    with engine.connect() as c:
        assert tuple(
            c.execute(
                text("select current_database(),current_user,inet_server_port()")
            ).one()
        ) == ("biblion_test", "biblion_test_app", 55432)
    yield engine
    assert engine.pool.checkedout() == 0
    engine.dispose()


@pytest.mark.parametrize("target", ["dev", "test"])
def test_runtime_permissions(target):
    engine = pool(local_url(target))
    with engine.connect() as c:
        db = "biblion_" + target
        assert c.scalar(text("select current_database()")) == db
        assert c.scalar(text("select current_user")) == db + "_app"
        assert c.scalar(text("select 1")) == 1
        for privilege in (
            "SELECT",
            "INSERT",
            "UPDATE",
            "DELETE",
            "TRUNCATE",
            "REFERENCES",
            "TRIGGER",
        ):
            assert c.scalar(
                text("select has_table_privilege('library_books',:p)"), {"p": privilege}
            ) == (privilege in ("SELECT", "INSERT"))
        assert not c.scalar(
            text(
                "select rolsuper or rolcreaterole or rolcreatedb or rolbypassrls from pg_roles where rolname=current_user"
            )
        )
        assert not c.scalar(text("select has_schema_privilege('public','CREATE')"))
        assert not c.scalar(
            text("select has_database_privilege(:db,'CONNECT')"),
            {"db": "biblion_test" if target == "dev" else "biblion_dev"},
        )
        assert not c.scalar(
            text("select has_table_privilege('users','DELETE,UPDATE,TRUNCATE')")
        )
        assert not c.scalar(
            text("select has_column_privilege('auth_sessions','user_id','UPDATE')")
        )
        assert c.scalar(
            text("select has_column_privilege('auth_sessions','revoked_at','UPDATE')")
        )
        assert not c.scalar(
            text("select pg_has_role(current_user,:owner,'MEMBER')"),
            {"owner": db + "_owner"},
        )
    engine.dispose()


def test_constraints_and_indexes(database):
    schema = inspect(database)
    assert {x["name"] for x in schema.get_check_constraints("users")} == {
        "email_normalized",
        "name_present",
        "valid_status",
        "hash_kind",
    }
    assert {x["name"] for x in schema.get_check_constraints("auth_sessions")} == {
        "positive_lifetime",
        "digest_size",
    }
    assert {x["name"] for x in schema.get_indexes("auth_sessions")} >= {
        "ix_auth_sessions_user_id",
        "ix_auth_sessions_expires_at",
    }
    assert (
        schema.get_foreign_keys("auth_sessions")[0]["options"]["ondelete"] == "CASCADE"
    )
    for table, unique in (("users", "email"), ("auth_sessions", "token_digest")):
        assert schema.get_pk_constraint(table)["constrained_columns"] == ["id"]
        assert schema.get_unique_constraints(table)[0]["column_names"] == [unique]
        for col in schema.get_columns(table):
            assert col["nullable"] == (col["name"] == "revoked_at")


def test_rollback_and_fk(database):
    address = uuid4().hex + "@example.org"
    encoded = Security().hasher.hash(token_urlsafe())
    with Session(database) as db:
        with pytest.raises(IntegrityError) as err, db.begin():
            for _ in range(2):
                db.add(
                    User(email=address, display_name="Reader", password_hash=encoded)
                )
                db.flush()
        assert err.value.orig.sqlstate == "23505"
        with db.begin():
            assert db.scalar(select(User).where(User.email == address)) is None
        with pytest.raises(IntegrityError) as err, db.begin():
            db.add(
                LoginSession(
                    user_id=uuid4(),
                    token_digest=token_bytes(32),
                    expires_at=datetime.now(UTC) + timedelta(hours=1),
                )
            )
            db.flush()
        assert err.value.orig.sqlstate == "23503"
        with pytest.raises(ProgrammingError), db.begin():
            db.execute(text("CREATE TABLE permission_probe (id int)"))


def test_migration_cycle():
    target = "migration_test"
    url = local_url(target, owner=True)
    assert (url.host, url.port, url.database) == (
        "127.0.0.1",
        55432,
        "biblion_migration_test",
    )
    engine = pool(url)
    config = Config("backend/alembic.ini", cmd_opts=Namespace(x=["target=" + target]))
    with engine.connect() as conn:
        assert tuple(
            conn.execute(
                text("select current_database(),current_user,inet_server_port()")
            ).one()
        ) == ("biblion_migration_test", "biblion_migration_test_owner", 55432)
    expected = {
        "users",
        "auth_sessions",
        "alembic_version",
        "library_books",
        "documents",
        "parse_usage",
        "book_insights",
        "insight_usage",
        "plan_versions",
        "plan_books",
        "reading_positions",
        "reading_events",
        "study_sessions",
        "annotations",
        "workflow_audit",
        "teachbacks",
        "knowledge_maps",
        "review_events",
        "quiz_attempts",
    }
    before = set(inspect(engine).get_table_names()) - expected
    command.upgrade(config, "head")
    command.check(config)
    command.downgrade(config, "base")
    assert set(inspect(engine).get_table_names()) == before | {"alembic_version"}
    command.upgrade(config, "0001_identity")
    assert "library_books" not in inspect(engine).get_table_names()
    user_id = uuid4()
    with Session(engine) as db, db.begin():
        db.add(
            User(
                id=user_id,
                email=f"{user_id}@example.org",
                display_name="Migration reader",
                password_hash=Security().hasher.hash(token_urlsafe()),
            )
        )
        db.flush()
        db.add(
            LoginSession(
                user_id=user_id,
                token_digest=token_bytes(32),
                expires_at=datetime.now(UTC) + timedelta(hours=1),
            )
        )

    def identity_snapshot():
        with engine.connect() as conn:
            return conn.execute(
                text(
                    "SELECT u.*, s.* FROM users u JOIN auth_sessions s ON s.user_id=u.id "
                    "WHERE u.id=:uid"
                ),
                {"uid": user_id},
            ).all()

    original = identity_snapshot()
    assert len(original) == 1
    command.upgrade(config, "0002_library")
    book_id = uuid4()
    with engine.begin() as c:
        c.execute(
            text(
                "INSERT INTO library_books (id,owner_id,title,origin,details) VALUES (:id,:owner,'Existing','manual','{}')"
            ),
            {"id": book_id, "owner": user_id},
        )

    def book_snapshot():
        with engine.connect() as c:
            return c.execute(
                text("select * from library_books where id=:id"), {"id": book_id}
            ).one()

    previous = book_snapshot()
    command.upgrade(config, "0003_documents")
    with engine.begin() as c:
        c.execute(
            text(
                "insert into documents(id,owner,book,name,kind,original,size,checksum,state) values (:id,:u,:b,'sample.pdf','pdf','a',1,encode(sha256('a'),'hex'),'failed')"
            ),
            {"id": book_id, "u": user_id, "b": book_id},
        )
        c.execute(
            text(
                "insert into parse_usage(id,owner,doc,location,checksum,provider,status,estimated_paise,reserved,calls) values (:id,:u,:id,0,encode(sha256('a'),'hex'),'akshar','reserved',50,1,'[]')"
            ),
            {"id": book_id, "u": user_id},
        )

    def attachments():
        with engine.connect() as c:
            return c.execute(
                text("select d.*,p.* from documents d join parse_usage p on p.doc=d.id")
            ).one()

    prior = attachments()
    command.upgrade(config, "0004_insights")
    with engine.begin() as c:
        c.execute(
            text(
                'insert into book_insights (book,owner,settings,fingerprint,result) values (:b,:u,\'{}\',\'fixture\',\'{"chosen":"Technical","line":"sample"}\')'
            ),
            {"b": book_id, "u": user_id},
        )
        c.execute(
            text(
                "insert into insight_usage (request,owner,book,fingerprint,terms,reserved,state) values (:b,:u,:b,'fixture','{}',1,'reserved')"
            ),
            {"b": book_id, "u": user_id},
        )

    def snapshots():
        with engine.connect() as c:
            return c.execute(
                text(
                    "select b.*,i.* from book_insights b join insight_usage i on i.book=b.book"
                )
            ).one()

    saved = snapshots()
    command.upgrade(config, "0005_planner")
    with engine.begin() as c:
        c.execute(
            text(
                """insert into plan_versions(id,owner,sequence,start,inputs,result) values (:b,:u,1,current_date,'{}','{"status":"feasible","validated": true,"slots":[]}')"""
            ),
            {"b": book_id, "u": user_id},
        )
        c.execute(
            text(
                "insert into plan_books(owner,version,book,first,last,remaining,seconds) values (:u,:b,:b,current_date,current_date,0,60)"
            ),
            {"b": book_id, "u": user_id},
        )

    def previous_plan():
        with engine.connect() as c:
            return c.execute(
                text(
                    "select v.*,b.* from plan_versions v join plan_books b on b.version=v.id"
                )
            ).one()

    historical = previous_plan()
    command.upgrade(config, "head")
    assert previous_plan() == historical
    command.downgrade(config, "0005_planner")
    assert previous_plan() == historical
    command.upgrade(config, "head")
    assert previous_plan() == historical
    assert snapshots() == saved
    command.downgrade(config, "0004_insights")
    assert snapshots() == saved and attachments() == prior
    command.upgrade(config, "head")
    assert snapshots() == saved
    assert attachments() == prior
    command.downgrade(config, "0003_documents")
    assert attachments() == prior
    command.upgrade(config, "head")
    assert attachments() == prior
    for revision in ("head", "0002_library", "head"):
        if revision == "head":
            command.upgrade(config, revision)
        else:
            command.downgrade(config, revision)
        assert previous == book_snapshot()
        assert identity_snapshot() == original
    assert identity_snapshot() == original
    command.downgrade(config, "0001_identity")
    assert identity_snapshot() == original
    command.upgrade(config, "head")
    assert identity_snapshot() == original
    command.check(config)
    assert set(inspect(engine).get_table_names()) == before | expected
    engine.dispose()


def test_library_schema(database):
    schema = inspect(database)
    table = "library_books"
    assert schema.get_pk_constraint(table)["constrained_columns"] == ["id"]
    (fk,) = schema.get_foreign_keys(table)
    assert fk["constrained_columns"] == ["owner_id"] and fk["referred_table"] == "users"
    assert fk["options"]["ondelete"] == "CASCADE"
    assert {tuple(c["column_names"]) for c in schema.get_unique_constraints(table)} == {
        ("owner_id", "isbn"),
        ("owner_id", "id"),
        ("owner_id", "origin", "record"),
    }
    assert {c["name"] for c in schema.get_check_constraints(table)} == {
        "source_identity",
        "isbn_shape",
        "page_bound",
        "book_data",
    }
    assert any(
        i["column_names"] == ["owner_id", "created_at", "id"]
        for i in schema.get_indexes(table)
    )
    with database.connect() as conn:
        for field, value, expected in [
            ("pages", 0, "page_bound"),
            ("isbn", "bad", "isbn_shape"),
            ("title", " ", "book_data"),
            ("origin", "openlibrary", "source_identity"),
            ("details", "[]", "book_data"),
            ("owner_id", uuid4(), None),
        ]:
            data = {
                "id": uuid4(),
                "owner_id": uuid4(),
                "title": "Test",
                "origin": "manual",
                "pages": 1,
                "isbn": None,
                "details": "{}",
            }
            data[field] = value
            with pytest.raises(IntegrityError) as err, conn.begin_nested():
                conn.execute(
                    text(
                        "insert into library_books(id,owner_id,title,origin,pages,isbn,details) values (:id,:owner_id,:title,:origin,:pages,:isbn,:details)"
                    ),
                    data,
                )
            if expected:
                assert err.value.orig.diag.constraint_name == expected
            else:
                assert err.value.orig.sqlstate == "23503"
