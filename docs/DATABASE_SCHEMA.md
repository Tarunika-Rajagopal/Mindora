# Storage and ownership

## Actual PostgreSQL 18.4 schema · 0001_identity

```mermaid
erDiagram
  users ||--o{ auth_sessions : owns
  users {
    uuid id PK
    varchar_254 email UK
    varchar_80 display_name
    varchar_512 password_hash
    varchar_12 status
    timestamptz created_at
    timestamptz updated_at
  }
  auth_sessions {
    uuid id PK
    uuid user_id FK
    bytea token_digest UK
    timestamptz created_at
    timestamptz expires_at
    timestamptz revoked_at "nullable"
  }
  alembic_version {
    varchar_32 version_num PK
  }
```

Only revoked_at is nullable. The two application tables use Python UUIDv4 defaults. Email is syntax checked and lowercased in Python. PostgreSQL enforces trimmed lowercase, @ after the first character and uniqueness. Names cannot be blank, status is active or disabled, and the password hash must have an Argon2id prefix. Timestamps default to database now for creation and initial account modification, with ORM on-update for user changes. All connections use UTC. Future UI rendering should convert instants to the viewer's selected zone only at display time.

The foreign key cascades on user deletion. The runtime cannot delete users. Sessions have unique 32-byte digests, expiration after creation and separate owner and expiry indexes. The unique constraints and primary keys provide lookup indexes. A revoked timestamp invalidates access immediately on subsequent checks. Alembic owns its separate version table. No preference or reading tables exist.

## Isolation and recovery

Use the [setup commands](../README.md) with the private 127.0.0.1:55432 cluster only. The local bootstrap checks the cluster data directory via the foundation operator, never the default server. It creates biblion_dev, biblion_test and biblion_migration_test. Each has independent suffixed roles: _owner for migrations and _app for requests. Each role password is generated locally and stored under the existing restricted .local directory. Separate credentials protect against accidental privilege use, not compromise of the same Windows account.

PUBLIC loses all database and public schema rights on those databases. Runtime gets CONNECT, schema USAGE, SELECT and INSERT on the two tables and UPDATE only for revoked_at. No table ownership, superuser, role creation, DB creation or DDL. No row-level security is claimed. SQLAlchemy uses a pool of five with up to five overflow, pre-ping, four-second checkout, three-second connection and five-second statement timeouts. A function-scoped transaction commits before returning the response, rolls back on errors and releases the session. See [PostgreSQL privileges](https://www.postgresql.org/docs/18/ddl-priv.html) and [SQLAlchemy PostgreSQL dialects](https://docs.sqlalchemy.org/en/20/dialects/postgresql.html).

Alembic requires an explicit allowlisted target. The environment checks live database, role and port. For each target use upgrade head, current and check. Destructive downgrade is permitted only for the disposable migration_test target. Never point tests at a development or external URL. No reset, drop or truncate of development data is permitted. Back up data before future schema changes. A schema downgrade alone cannot recover deleted rows.

```powershell
alembic -c backend/alembic.ini -x target=dev check
alembic -c backend/alembic.ini -x target=migration_test downgrade base
alembic -c backend/alembic.ini -x target=migration_test upgrade head
alembic -c backend/alembic.ini -x target=migration_test check
```

## Logical roadmap only

Everything below except the user identity is prospective. Lines represent relationships, not current foreign keys.

```mermaid
erDiagram
  Book ||--o{ Edition : has
  Edition ||--o{ CollectionItem : identifies
  User ||--o{ CollectionItem : owns
  CollectionItem ||--o{ AuthorizedDocument : permits
  AuthorizedDocument ||--o{ PageOrAnchor : locates
  CollectionItem ||--o{ Journey : tracks
  Journey ||--o{ Plan : schedules
  Journey ||--o{ Progress : records
  Journey ||--o{ ReadingSession : contains
  ReadingSession ||--o{ Annotation : notes_and_highlights
  Journey ||--o{ Quiz : offers
  Quiz ||--o{ Attempt : receives
  Attempt ||--o{ ComprehensionEvidence : supports
  Concept ||--o{ ComprehensionEvidence : concerns
  User ||--o{ MemoryRecord : owns
  Concept ||--o{ MemoryRecord : revisited
  User ||--o{ GraphNode : owns
  GraphNode ||--o{ GraphEdge : source
  GraphNode ||--o{ GraphEdge : destination
  User ||--o{ AIInteraction : authorizes
  AIInteraction ||--o{ UsageRecord : meters
```

Future collection, content, annotation, learning, graph, interaction and billing records require explicit owner IDs and owner-qualified relationships, including both endpoints of each edge. Verify owner on every read, write, search, cache hit and export. Only authorized edition spans may feed prompts. Plans must share owner time limits, progress remains independent of assessment, and fiction graphs require revealed-position filtering. Shared public bibliographic metadata never grants private content access. User-specific concepts and evidence remain private. No future table has been migrated.

## Stage 3 revision 0002_library

The library_books primary key is a UUID. owner_id references users.id with delete cascade. title and origin are required. Nullable record, isbn and pages store edition identity, canonical ISBN-13 and page count. details is a required JSONB object containing the remaining edition fields, including retrieval time, author list and conflict evidence. created_at is a database timestamp with time zone. The library_order index covers owner_id, created_at and id.

Unique keys cover (owner_id, isbn) and (owner_id, origin, record). Null identifiers allow distinct manual editions. The source_identity, isbn_shape, page_bound and book_data checks restrict origin/record pairs, ISBN shape, page bounds, nonblank titles and JSON structure. Python checks the checksum and validates nested metadata. Runtime roles have SELECT and INSERT. Python applies the owner filter. The migration owner is separate. Downgrade removes this table only on migration_test. Back up and use forward repairs for persistent targets.

See the [canonical metadata contract](METADATA_SCHEMA_AND_PROVENANCE.md) for field validation, ownership and permanent identity. The disposable migration test compares a complete synthetic user and session across the library upgrade, rollback and reapplication.

## Revision 0003_documents

[Document schema and provenance](DOCUMENT_SCHEMA_AND_PROVENANCE.md) specifies the new owner/book key, documents and parse_usage tables and extraction contract. Runtime grants allow SELECT, INSERT and DELETE on documents and UPDATE only on state, started, attempt, report and issue. parse_usage permits SELECT, INSERT and updates to job, status, confirmed and calls only. No file paths, API keys or source text belong in the financial ledger. Downgrade is restricted to migration_test.

## Stage 5 | Book intelligence

0004_insights follows 0003_documents. book_insights stores one JSONB result and settings per book, an evidence fingerprint, timestamp and owner/book FK with cascade. insight_usage holds a separate financial audit with unique request fingerprint. No runtime ledger deletion or confirmed-credit edits. Rollback only on migration_test. See [budget](STAGE_05_API_BUDGET.md).

## Stage 6 | Reading planner

Revision 0005_planner follows 0004_insights. plan_versions stores owner, version UUID, sequence, predecessor, start, UTC creation, JSONB inputs and validated result. Highest owner sequence is current. Unique owner/sequence, owner/id and owner/previous protect the chain. plan_books uses version/book primary key, owner-qualified version and library FKs and date, remaining and cost checks. Both grant SELECT and INSERT only. No earlier migration changed. See [domain](PLANNING_DOMAIN_MODEL.md).

## Stage 7 | Reading evidence

0006_reading follows 0005_planner. reading_positions has a document UUID primary key, owner/document cascading foreign key, unit 1?32, nonnegative block and positive revision. reading_events uses a UUID primary key, inclusive range 1?100000, JSONB payload and unique withdrawal target referencing the same owner/book/id. reader_order indexes owner, book and receipt time. Event document IDs remain historical after file removal. Both tables enforce owner/book references and 64-character stamps. The app can select and insert both and update only unit, block, revision, stamp and at on positions. Downgrade is restricted to migration_test.
