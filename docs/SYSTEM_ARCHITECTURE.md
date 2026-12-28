# Stage 2 · Identity foundation

The owner authorized Stage 2 only. The Stage 0 acceptance gate requires authenticated owner-only persistence, denied unauthorized access and recoverable database changes. No module FR is assigned to Stage 2. Registration and login exercise the first step of the approved workflow.

```mermaid
flowchart TD
    Browser --> Next[Next.js account pages]
    Next -->|same-origin /api/v1 rewrite| API[FastAPI routes and request guards]
    API --> Validation[Pydantic contracts]
    API --> Dependencies[DB session and authenticated principal]
    Dependencies --> Service[Identity service]
    API --> Service
    Service --> Security[Argon2id and opaque token policy]
    Service --> Repository[Owner-scoped SQLAlchemy queries]
    Repository --> PG[(PostgreSQL)]
    Config[Environment and local credential selection] --> Dependencies
    Alembic[Alembic migration owner] --> PG
    API --> Errors[Safe errors and correlation IDs]
```

A synchronous modular monolith keeps transactions local. One API process owns a bounded in-memory login limiter. Horizontal scaling needs shared throttling and trusted proxy configuration before deployment. Next renders a public shell template and requests identity from the backend on entry. Private data never comes from static markup. Server sessions permit immediate revocation at the cost of a database read. The API owns authorization even when navigation guards run.

| Baseline | Responsible boundary |
|---|---|
| NFR-001–003, 005 | Password policy, cookies, session join and principal-scoped lookup, separate roles |
| NFR-008–009 | Strict input models, origin and header checks, request throttling |
| NFR-012–013, 015 | Unique constraints, transactions, rollback and readiness errors |
| NFR-018, 020, 024 | Responsive labelled forms, keyboard actions, loading and failure feedback |
| NFR-037–040 | Minimize account fields and prohibit external disclosure by default |

Future only: backend adapters for Sarvam 105B, Saaras v4, Bulbul v4 Flash, Akshar Document AI Parse, Translate and conditional Samvaad. Recheck branding and contracts before integration. No provider client exists. RAG and graph services must scope all inputs by validated owner, edition, content permission and reading boundary. Orchestration may propose operations only through deterministic policy checks. No uploaded pages or learning records leave the system by default. Require authorization, purpose limitation and minimal excerpts before any external processing.

## Stage 3 update

The Stage 2 scope above is historical. Stage 3 is authorized and in progress. The Next.js library sends same-origin JSON to FastAPI. Python derives ownership from the session, validates inputs, queries Open Library, ranks observations and issues temporary selection IDs. Only explicit selection or manual creation writes an edition snapshot to PostgreSQL. The application has no document ingestion or content entitlement path. See [metadata operations](BOOK_METADATA_ACQUISITION.md).

The [Stage 3 sequence diagram](BOOK_METADATA_ARCHITECTURE.md) traces owner-scoped search and saving. [Provider decisions](METADATA_PROVIDER_REPORT.md) explain why only Open Library is active.

## Stage 4 update

The [document processing architecture](DOCUMENT_INGESTION_ARCHITECTURE.md) adds authenticated attachment, private storage, a separate PostgreSQL-backed worker and owner verification. Start the worker with the same APP_ENV as the API. No reader, learning features or generalized orchestration are enabled.

## Stage 5 | Book intelligence

The Stage 5 FastAPI routes resolve owner-scoped catalog and validated document evidence synchronously. Local Python selects a reading policy. No new worker or dependency. See [motivation](BOOK_MOTIVATION_ARCHITECTURE.md) and [genre](GENRE_INTELLIGENCE_ARCHITECTURE.md).

## Stage 6 | Reading planner

Library planner → session-scoped FastAPI routes → local Python estimates, scheduling and validation → atomic PostgreSQL append. No new worker. See [architecture](READING_PLANNER_ARCHITECTURE.md) and [algorithm](SCHEDULING_ALGORITHM.md).

## Stage 7 | Reading evidence

Library uses a same-origin authenticated [reader](DIGITAL_READER_ARCHITECTURE.md). The ingestion subprocess renders PDF images from private bytes. Original EPUB evidence supplies text. The reading router stores bookmarks separately from confirmed claims and asks the planner for signed previews only on demand.
