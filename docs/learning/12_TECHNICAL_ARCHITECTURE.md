# Oru click-oda full journey

Browser-la Save book click pannum bodhu UI oru JSON request anuppum. JSON-na field name + value pair. Next.js request-a FastAPI-kku forward pannum. FastAPI session-la owner yaaru-nu check pannum. Python data valid-aa nu paathu SQLAlchemy moolama PostgreSQL-la save pannum. Thirumba book ID response varum. React list update pannum.

```mermaid
flowchart LR
 U["Reader / Edge"] --> N["Next.js + React :3000"]
 N -->|"/api/v1/* rewrite"| F["FastAPI :8000"]
 F --> A["Session + input checks"]
 A --> B["Python business rules"]
 B --> S["SQLAlchemy / psycopg"]
 S --> P[("PostgreSQL :55432")]
 P <--> W["Ingestion worker"]
 W --> X["PyMuPDF, EPUB, RapidOCR"]
 B --> R["Local MiniLM + BM25"]
 B --> M["FSRS, NetworkX, heuristics"]
 B -->|optional search| O["Open Library"]
 B --> G["Consent and budget checks"]
 G -. approved only .-> V["Sarvam services"]
```

## Stack eppadi connect aagudhu?

|Technology and version|Edhukku, enga?|
|---|---|
|Node 24.15.0, npm 11.12.1|Verified build host. npm lock use panni frontend dependencies install pannum. Node Next server run pannum|
|Next.js 16.5.3, React and React DOM 19.3.1|App Router page files URL define pannum. React state busy, error, selected edition manage pannum. next.config.mjs API rewrite browser same origin maintain pannum|
|TypeScript 5.9.3, Tailwind 4.3.5|Field type mistakes build time-la catch. Utility styles responsive card layout-ku|
|@xyflow/react 13.1.0|Backend graph nodes/edges interactive canvas-la render pannum|
|Python 3.13.3, FastAPI 0.168.5, Uvicorn 0.58.0, Pydantic 2.14.4|HTTP server, route dispatch, typed validation. Invalid request backend-la stop aagum|
|PostgreSQL 18, SQLAlchemy 2.0.59, psycopg 3.3.11, Alembic 1.20.1|Relational records and transactions. Python query → driver → DB. Alembic schema versions track pannum|
|argon2-cffi 25.1.0|security.py Argon2id login secret hash verify pannum. Raw session token-ku SHA-256 digest separate|
|PyMuPDF 2.3, defusedxml 0.7.1|PDF pages and EPUB XML processing. Archive paths, content validation separate|
|RapidOCR 3.10.1, OpenCV headless 5.1.0.95, Pillow 13.0.0|Scanned image preparation, OCR text extraction. Dependency risk chapter 15|
|paraphrase-multilingual-MiniLM-L12-v2, tokenizers 0.22.2, ONNX Runtime 1.32.0, NumPy 2.5.5|Local CPU inference, vector similarity. tests/setup_minilm.py revision and SHA verify pannum|
|FSRS 6.3.5, NetworkX 3.7|Review time estimate, graph dependency traversal. Equivalent deterministic operations-ku chat call thevai illa|
|HTTPX 0.29.0|External service adapter HTTP request and timeout|
|pytest 9.2.0, Playwright Core 1.66.1, ESLint 10.17.0, Ruff 0.17.8|Backend assertions, Edge journeys, TypeScript/JS and Python quality checks|

## Database map

Primary key-na oru row-oda unique ID. Foreign key-na linked table row reference. Oru owner-kku pala books, oru book-kku pala documents. Book ID mattum therinja access kidaikkaadhu. Owner match venum.

|Tables|Relationship and purpose|
|---|---|
|users → auth_sessions|Account and session lifecycle. Logout session revoke pannum|
|users → library_books → documents|Owner, edition, original source and extraction state|
|book_insights|Saved book policy, motivation context|
|plan_versions → plan_books|Previous version link, books covered in schedule|
|reading_positions, reading_events|Current place versus immutable-style claims and reversals|
|study_sessions, annotations|Time state history and anchored notes, marks|
|quiz_attempts, review_events|Quiz evidence and separate recall ratings|
|knowledge_maps, teachbacks|Saved concept graph and application feedback|
|workflow_audit|Reader action replay and outcome|
|insight_usage, parse_usage|Provider reservations and reconciliation. Billing account truth separate|

[Exact schema](../FINAL_SCHEMA.md) · [Architecture](../FINAL_ARCHITECTURE.md) · [Dependencies](../../backend/requirements.txt) · [Browser packages](../../frontend/package.json).

## Security flow

Untrusted browser body-la owner value vandhaalum identity session moolama dhaan. Credentials submit-la same-origin cookie transport, X-Biblion-Request header, server boundary checks irukku. Protected operation-ku session expiry, owner scope, input size and revision verify pannum. Upload process-kku separate worker. File queue accept aana 202-na processing complete-nu artham illa. Wrong edition illa outdated stamp-na fresh state reload pannu.

## Small example — read-only reasoning

```json
{"title":"River","edition":"A","pages":7}
```

Idhu POST /api/v1/library/books/manual body example. Itha run pannala. catalog/api.py manual → catalog/library.py manual_entry. Response ID kidaicha apram dhaan /reading/{book} path usable. {book} place-la actual ID varum.

## Endpoint index

GET-na server-la irundhu data fetch. POST-na input submit. Dashboard POST snapshot read pannum. Ella POST-um write illa. Paths source [OpenAPI snapshot](../FINAL_OPENAPI.json). Handler name chapter 06-la search pannu.

|Method|Path|Handler / action|
|---|---|---|
|GET|/health|Health|
|GET|/api/v1/health/ready|Ready|
|POST|/api/v1/auth/register|Register|
|POST|/api/v1/auth/login|Login|
|GET|/api/v1/auth/me|Me|
|POST|/api/v1/auth/logout|Logout|
|POST|/api/v1/reading/{book}/workflow|Workflow|
|GET|/api/v1/reading/{book}/workflow/health|Health|
|POST|/api/v1/dashboard|Dashboard|
|POST|/api/v1/reading/{book}/practice|Practice|
|POST|/api/v1/reading/{book}/practice/answer|Answer|
|GET|/api/v1/reading/{book}/recovery|Recovery|
|POST|/api/v1/reading/{book}/graph|Graph|
|POST|/api/v1/reading/{book}/memory|Memory|
|POST|/api/v1/reading/{book}/memory/rate|Rate|
|POST|/api/v1/reading/{book}/learning|Learning|
|POST|/api/v1/reading/{book}/quiz|Preview|
|POST|/api/v1/reading/{book}/quiz/answer|Submit|
|POST|/api/v1/books/search|Search|
|GET|/api/v1/library/books|Books|
|POST|/api/v1/library/books|Select Book|
|POST|/api/v1/library/books/manual|Manual|
|GET|/api/v1/library/books/page/{page}|More|
|GET|/api/v1/library/books/{key}|Book|
|POST|/api/v1/library/books/{book}/documents|Upload|
|GET|/api/v1/library/books/{book}/documents|Listing|
|GET|/api/v1/documents/{doc}|Detail|
|POST|/api/v1/documents/{doc}|Change|
|GET|/api/v1/documents/{doc}/original|Original|
|POST|/api/v1/insights/start|Start|
|GET|/api/v1/library/books/{book}/insights|Read|
|POST|/api/v1/library/books/{book}/insights|Generate|
|GET|/api/v1/plans|History|
|GET|/api/v1/plans/older/{before}|Older|
|GET|/api/v1/plans/{version}|Detail|
|POST|/api/v1/plans/preview|Preview|
|POST|/api/v1/plans/confirm|Confirm|
|GET|/api/v1/plans/sources/{book}|Sources|
|GET|/api/v1/reading/{book}|Summary|
|GET|/api/v1/reading/{book}/files/{doc}|Open File|
|GET|/api/v1/reading/{book}/files/{doc}/{unit}|Content|
|POST|/api/v1/reading/{book}/files/{doc}/position|Move|
|POST|/api/v1/reading/{book}/events|Record|
|POST|/api/v1/reading/{book}/revision|Revise|
|POST|/api/v1/reading/{book}/study/session|Session|
|POST|/api/v1/reading/{book}/study/notes|Save|
|POST|/api/v1/reading/{book}/study/notes/{key}/delete/{revision}|Remove|
|GET|/api/v1/reading/{book}/study|Notebook|
|POST|/api/v1/reading/{book}/ask|Ask|
|POST|/api/v1/reading/{book}/voice/listen|Listen|
|POST|/api/v1/reading/{book}/voice/translate|Translate|
|POST|/api/v1/reading/{book}/voice/speak|Playback|
