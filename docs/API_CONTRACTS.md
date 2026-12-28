# Stage 2 HTTP contracts

Local API http://127.0.0.1:8000, OpenAPI /openapi.json and Swagger /docs. Browser uses Next at http://127.0.0.1:3000 with same-origin /api/v1 proxy. No query parameters on versioned routes. POST requires application/json, Origin matching FRONTEND_ORIGIN exactly and X-Biblion-Request set to 1. Use a browser-managed cookie, never a user ID. Examples are illustrative templates with placeholders, not test output or real credentials.

| Method and route | Access and body | Success |
|---|---|---|
| GET /health | Public, no DB dependency | 200 {"status":"ok"} |
| GET /api/v1/health/ready | Public, probes access to both tables | 200 {"status":"ready"}, 503 when unavailable |
| POST /api/v1/auth/register | Public {"display_name":"Reader","email":"reader@example.org","password":"<private passphrase>"} | 202 {"status":"registered"} even for duplicates. Existing account unchanged. No login. |
| POST /api/v1/auth/login | Public {"email":"reader@example.org","password":"<private passphrase>"} | 200 account JSON and Set-Cookie. Invalid credentials 401. |
| GET /api/v1/auth/me | Active session only | 200 account JSON or 401 |
| POST /api/v1/auth/logout | Active session plus {} | 200 {"status":"signed_out"} plus cookie deletion, or 401 |

Account shape: `{"id":"<uuid>","email":"reader@example.org","display_name":"Reader"}`. Only these fields leave the account service. No hashes or raw tokens in JSON. Readiness includes X-Biblion-Test: 1 only in test mode. Cache-Control is no-store. Error example: `{"code":"authentication_required","message":"Please sign in.","request_id":"<uuid>"}`. The server-generated UUID is also returned in X-Request-ID.

| Status | Safe code or use |
|---|---|
| 400 | interrupted or invalid HTTP request |
| 401 | invalid_credentials or authentication_required |
| 403 | csrf or origin |
| 404, 405 | request_error for unsupported routes or methods |
| 413, 415 | size above 8192 bytes or media_type other than JSON |
| 422 | invalid_input including additional fields |
| 429 | slow_down, retry after a minute |
| 500, 503 | internal or unavailable, no internal exception returned |

Authentication payloads must never be supplied in URLs. Passwords use 15–256 characters and at most 1024 UTF-8 bytes. Display names use 1–80 trimmed characters. Browser navigation requires JavaScript. A static /account shell can return HTTP 200 before authentication. No identity is included in that HTML. Its protected data endpoint enforces authentication and the browser redirects on 401.

## Stage 3 metadata

All routes below use the /api/v1 prefix and require a session. POST requires application/json, the exact configured Origin and X-Biblion-Request set to 1. No URL queries. Request bodies are limited to 8192 bytes.

| Method and path | Input | Success |
|---|---|---|
| POST /books/search | One of title and/or author, isbn, or work (OL followed by digits and W). Optional language and integer page 1-10. ISBN uses page 1. | 200 with items, cached source names and issues by source |
| POST /library/books | candidate_id UUID from the current reader's result | 201 saved view with permanent id |
| POST /library/books/manual | Required title, optional subtitle, authors, isbn, publisher, published, language, edition, pages and categories | 201 saved manual view |
| GET /library/books | None | 200 first 24 records, newest first |
| GET /library/books/page/{page} | Integer 1-100000 | 200 array, possibly empty |
| GET /library/books/{key} | Saved UUID | 200 saved view |

Example search body `{"isbn":"0141439513"}`. Example manual body `{"title":"Private edition","authors":["A. Reader"],"published":"2020-04"}`. Arrays allow 12 entries each. Pages must be an integer from 1 to 100000. Dates accept year, month or day precision. Unknown scalar fields may be null. See backend/catalog/domain.py for the complete View, including origin, record, work, retrieved, supplied_isbns, isbn10, precision, source_url, cover_url, warnings and competing.

Errors include 401 for missing sessions, 403 for origin/header failure, 404 for missing, foreign or expired selections and unavailable books, 409 for owner duplicates, 413 for size, 415 for media type, 422 for invalid fields, 429 for throttling and 503 for unavailable sources. Empty matches are successful empty results.

A search result id is temporary. Pass it as candidate_id only to selection. Persist the returned library id for later owner-scoped reads. See the [field contract](METADATA_SCHEMA_AND_PROVENANCE.md) and [source limitations](METADATA_PROVIDER_REPORT.md).

## Stage 4 documents

All routes below require the active owner session under /api/v1. Existing origin and X-Biblion-Request controls apply to POST. Inspect the generated /openapi.json for request schemas. Use no query parameters.

| Method and path | Request and response |
|---|---|
| POST /library/books/{book}/documents | multipart/form-data with file and permission=local. Returns 202 Summary, including stable document id, book, name, checksum, size, kind, state, attempt and issue. An identical attachment returns its current summary. |
| GET /library/books/{book}/documents | Newest first owner summaries, up to the 20-document owner limit. |
| GET /documents/{doc} | Summary plus source title, expected and unresolved counts, units with locations, method, quality, reason, warnings and at most 240 sample characters per unit. |
| GET /documents/{doc}/original | Attachment with generated name and application/octet-stream. Never rendered inline. |
| POST /documents/{doc} | JSON action cancel, retry, confirm, correct, external or remove. Returns state. Corrections require zero-based index and full location text up to 1500 characters. External requests require the selected index and explicit boolean consent. |

401 indicates no session. 403 covers missing permission, disclosure or budget denial. Missing and foreign targets return 404. Invalid transitions and duplicates of paid operations return 409. Excess size is 413, unsupported type 415, invalid document 422, busy upload 429 and unavailable storage or provider 503. Extraction errors after acceptance appear as failed with a safe issue. An operator must run the worker for queued work. Deletion removes original and report. See [usage policy](STAGE_04_API_BUDGET.md).

## Stage 5 | Book intelligence

Authenticated POST /api/v1/insights/start and GET or POST /api/v1/library/books/{book}/insights provide temporary or saved motivation and genre policy. See [requests and errors](BOOK_MOTIVATION_ARCHITECTURE.md).

## Stage 6 | Reading planner

All paths below /api/v1/plans use the existing session, JSON, origin and request-header controls. OpenAPI models derive from backend/planner/api.py and domain.py.

| Method and suffix | Response |
|---|---|
| GET root | Latest three versions in descending order |
| GET /older/{before} | Up to three earlier versions by exclusive sequence |
| GET /{version} | Owner-specific Version |
| GET /sources/{book} | Current policy, page rate and eligible source candidates |
| POST /preview | RequestPlan → Preview with Result, optional signature and Unix expiry |
| POST /confirm | Original inputs, signature and expires → 201 Version |

Send start, timezone, week, exceptions, books, previous, baseline and reason as described in [domain](PLANNING_DOMAIN_MODEL.md). Revision reuses both POST routes. Feasibility failures return structured 200 previews without signature. Invalid fields return 422, absent credentials 401, foreign resources 404, stale version 409 and saturation 429. No query parameters or client allocations.

## Stage 7 | Reading evidence

All paths relative to /api/v1/reading/{book}. Existing session and mutation headers apply. JSON only, no-store.

| Method and suffix | Request -> result |
|---|---|
| GET base | edition, sources, physical coverage, claims with pace and plan state |
| GET /files/{doc} | metadata, source stamp and saved unit/block/revision |
| GET /files/{doc}/{unit} | one-based index -> stamp and base64 png or chapter text blocks |
| POST /files/{doc}/position | stamp, expected revision (initial 0), unit and zero-based block -> updated revision |
| POST /events | UUID id, edition, confirmed true and either undo UUID or first, last, day and optional minutes (physical) or document and stamp with optional printed PDF start or active seconds (digital) -> replayed and summary |
| POST /revision | empty object -> inputs and preview for /api/v1/plans/confirm |

401 invalid session, 404 inaccessible resource, 409 stale evidence, collision or gaps, 416 unsupported byte ranges, 422 invalid inputs. See [reconciliation](READING_PROGRESS_SYNCHRONIZATION.md).
