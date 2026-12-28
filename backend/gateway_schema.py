import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


def table(meta):
    c = sa.Column
    return sa.Table(
        "workflow_audit",
        meta,
        c("owner", sa.Uuid, sa.ForeignKey("users.id"), primary_key=True),
        c("id", sa.Uuid, primary_key=True),
        c("signature", sa.String(64), nullable=False),
        c("receipt", JSONB, nullable=False),
        c(
            "at",
            sa.DateTime(timezone=True),
            server_default=sa.func.clock_timestamp(),
            nullable=False,
        ),
        sa.CheckConstraint("length(signature)=64 and receipt ? 'decision'"),
        sa.Index("audit_rate", "owner", "at"),
    )
