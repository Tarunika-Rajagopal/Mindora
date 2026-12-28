"""Only identity and revocable sessions."""

import sqlalchemy as sa
from alembic import op

revision = "0001_identity"
down_revision = None


def upgrade(*, target, role):
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid, primary_key=True),
        sa.Column("email", sa.String(254), nullable=False, unique=True),
        sa.Column("display_name", sa.String(80), nullable=False),
        sa.Column("password_hash", sa.String(512), nullable=False),
        sa.Column("status", sa.String(12), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.CheckConstraint(
            "email = lower(btrim(email)) AND position('@' in email)>1",
            name="email_normalized",
        ),
        sa.CheckConstraint("length(btrim(display_name))>0", name="name_present"),
        sa.CheckConstraint("status in ('active','disabled')", name="valid_status"),
        sa.CheckConstraint("password_hash LIKE '$argon2id$%'", name="hash_kind"),
    )
    op.create_table(
        "auth_sessions",
        sa.Column("id", sa.Uuid, primary_key=True),
        sa.Column(
            "user_id",
            sa.Uuid,
            sa.ForeignKey("users.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("token_digest", sa.LargeBinary, nullable=False, unique=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True)),
        sa.CheckConstraint("expires_at > created_at", name="positive_lifetime"),
        sa.CheckConstraint("length(token_digest)=32", name="digest_size"),
    )
    for column in ("expires_at", "user_id"):
        op.create_index("ix_auth_sessions_" + column, "auth_sessions", [column])
    # Role is selected from the fixed target allowlist, never from request input.
    grantee = op.get_bind().dialect.identifier_preparer.quote_identifier(role)
    op.execute(f"GRANT SELECT, INSERT ON users, auth_sessions TO {grantee}")
    op.execute(f"GRANT UPDATE (revoked_at) ON auth_sessions TO {grantee}")


def downgrade(*, target, role):
    if target != "migration_test":
        raise RuntimeError("Downgrade allowed only in disposable migration_test")
    op.drop_table("auth_sessions")
    op.drop_table("users")
