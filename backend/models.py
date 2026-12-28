from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from backend.gateway_schema import table as gateway_table
from backend.graph_schema import table as graph_table
from backend.ingestion.schema_v1 import tables
from backend.insights.schema import tables as insight_tables
from backend.memory_schema import table as memory_table
from backend.planner.schema import tables as plan_tables
from backend.practice_schema import table as practice_table
from backend.quiz_schema import table as quizzes
from backend.reading.schema import tables as reading_tables
from backend.study_schema import tables as study_tables


class Base(DeclarativeBase):
    pass


documents, usage = tables(Base.metadata)
insights, insight_usage = insight_tables(Base.metadata)
plans, plan_books = plan_tables(Base.metadata)
positions, reading_events = reading_tables(Base.metadata)


class LibraryBook(Base):
    __tablename__ = "library_books"
    __table_args__ = (
        UniqueConstraint("owner_id", "isbn", name="owner_isbn"),
        UniqueConstraint("owner_id", "id", name="book_owner_identity"),
        UniqueConstraint("owner_id", "origin", "record", name="owner_record"),
        Index("library_order", "owner_id", "created_at", "id"),
        CheckConstraint(
            "origin='manual' AND record IS NULL OR origin='openlibrary' AND record IS NOT NULL AND record ~ '^OL[0-9]{1,15}M$'",
            name="source_identity",
        ),
        CheckConstraint(
            "isbn IS NULL OR isbn ~ '^97[89][0-9]{10}$'", name="isbn_shape"
        ),
        CheckConstraint("pages BETWEEN 1 AND 100000", name="page_bound"),
        CheckConstraint(
            "length(btrim(title))>0 AND jsonb_typeof(details)='object'",
            name="book_data",
        ),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    owner_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(240))
    origin: Mapped[str] = mapped_column(String(16))
    record: Mapped[str | None] = mapped_column(String(20))
    isbn: Mapped[str | None] = mapped_column(String(13))
    pages: Mapped[int | None]
    details: Mapped[dict] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint(
            "email = lower(btrim(email)) AND position('@' in email)>1",
            name="email_normalized",
        ),
        CheckConstraint("length(btrim(display_name))>0", name="name_present"),
        CheckConstraint("status in ('active','disabled')", name="valid_status"),
        CheckConstraint("password_hash LIKE '$argon2id$%'", name="hash_kind"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    display_name: Mapped[str] = mapped_column(String(80))
    password_hash: Mapped[str] = mapped_column(String(512))
    status: Mapped[str] = mapped_column(String(12), default="active")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class LoginSession(Base):
    __tablename__ = "auth_sessions"
    __table_args__ = (
        CheckConstraint("expires_at > created_at", name="positive_lifetime"),
        CheckConstraint("length(token_digest)=32", name="digest_size"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), index=True
    )
    token_digest: Mapped[bytes] = mapped_column(unique=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


study_sessions, annotations = study_tables(Base.metadata)

quiz_attempts = quizzes(Base.metadata)

review_events = memory_table(Base.metadata)

knowledge_maps = graph_table(Base.metadata)

teachbacks = practice_table(Base.metadata)

workflow_audit = gateway_table(Base.metadata)
