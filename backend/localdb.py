"""Local development only. Run from the root after tests/postgres.ps1 start."""

import sys
from pathlib import Path
from secrets import token_urlsafe

import psycopg
from psycopg import sql
from sqlalchemy import URL

ROOT = Path(__file__).resolve().parents[1] / ".local"
HOST = "127.0.0.1"
PORT = 55432
TARGETS = ("dev", "test", "migration_test")


def names(target):
    if target not in TARGETS:
        raise ValueError("Unknown local target")
    name = f"biblion_{target}"
    return name, name + "_owner", name + "_app"


def local_url(target, owner=False):
    db, migration, runtime = names(target)
    role = migration if owner else runtime
    return URL.create(
        "postgresql+psycopg",
        username=role,
        password=(ROOT / role).read_text().strip(),
        host=HOST,
        port=PORT,
        database=db,
    )


def provision():
    if not (ROOT / "pgdata" / "PG_VERSION").exists():
        raise RuntimeError("Start the private local cluster first")

    def connect(db):
        return psycopg.connect(
            host=HOST,
            port=PORT,
            dbname=db,
            user="foundation",
            password=(ROOT / "pg-password").read_text().strip(),
            autocommit=True,
            connect_timeout=4,
        )

    ident = sql.Identifier
    with connect("postgres") as admin:
        if (
            Path(admin.execute("show data_directory").fetchone()[0]).resolve()
            != (ROOT / "pgdata").resolve()
        ):
            raise RuntimeError("Unexpected cluster")
        for target in TARGETS:
            db, owner, app = names(target)
            for role in (owner, app):
                path = ROOT / role
                if not admin.execute(
                    "select 1 from pg_roles where rolname=%s", (role,)
                ).fetchone():
                    if not path.exists():
                        with path.open("x") as f:
                            f.write(token_urlsafe(32))
                    verifier = admin.pgconn.encrypt_password(
                        path.read_bytes(), role.encode(), b"scram-sha-256"
                    ).decode()
                    admin.execute(
                        sql.SQL(
                            "CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT PASSWORD {}"
                        ).format(ident(role), sql.Literal(verifier))
                    )
                elif not path.exists():
                    raise RuntimeError("Unexpected existing role")
            row = admin.execute(
                "select pg_get_userbyid(datdba) from pg_database where datname=%s",
                (db,),
            ).fetchone()
            if not row:
                admin.execute(
                    sql.SQL("CREATE DATABASE {} OWNER {}").format(
                        ident(db), ident(owner)
                    )
                )
            elif row[0] != owner:
                raise RuntimeError("Unexpected database owner")
            admin.execute(
                sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(ident(db))
            )
            admin.execute(
                sql.SQL("GRANT CONNECT ON DATABASE {} TO {}").format(
                    ident(db), ident(app)
                )
            )
            with connect(db) as conn:
                conn.execute("REVOKE ALL ON SCHEMA public FROM PUBLIC")
                conn.execute(
                    sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(ident(app))
                )
            print(db, "prepared")


if __name__ == "__main__":
    try:
        provision()
    except (OSError, RuntimeError, ValueError, psycopg.Error):
        sys.exit(
            "Provisioning failed. Check local cluster, ownership and credentials privately."
        )
