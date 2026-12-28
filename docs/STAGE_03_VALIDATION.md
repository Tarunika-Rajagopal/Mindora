# Stage 3 completion report | Book Metadata Acquisition

**Decision on 2026-12-27: PASS.** The frozen Stage 3 gate and all 50 supplied supplementary criteria have evidence. C01 reconciles the original register, C02 completes the documentation and C03 records optional Google Books as fixture-only. No mandatory blockers remain. Stages 4 through 20 are locked pending explicit project-owner authorization.

## Frozen gate

| Requirement | Result | Evidence |
|---|---|---|
| ACCEPTANCE_CRITERIA.md, stage 3 and FR-M04-001 | PASS | Live title, author and ISBN searches returned identifiable candidates. Work OL66554W returned multiple editions. Edge selected a specific conflicting edition through the real backend using controlled source data. |
| FR-M04-003, Stage 3 portion | PASS | A provider-free API test saved private metadata after an unavailable search. Edge saved a title alone and retrieved it after sign-in. No file, lookup match or text permission was required. |
| FR-M04-005, edition and provenance portion | PASS | A selected snapshot retained its record, source URL, retrieval time, fields and competing values under a permanent UUID. The API rejects supplied text and file fields. |
| M04 content boundary | PASS for metadata | Only search, selection, manual creation, listing and detail routes exist for books. No content access is granted. Linking, chapters, corrected scans, photo and document ingestion belong to locked Stage 4 and were excluded. |

## Execution record

- Targeted closure preserved all 60 tests and strengthened test_migration_cycle, test_reconciliation and test_google_fixture_only. Final `python -m pytest -q --tb=short` returned **60 passed in 20.98s**. No tests skipped. Ruff check passed and Ruff format reported 24 files already formatted. pip check found no broken requirements.
- All three local databases reached 0002_library on PostgreSQL port 55432. Only biblion_migration_test underwent downgrade. The runtime roles had SELECT and INSERT on library_books, without UPDATE, DELETE, TRUNCATE, REFERENCES or TRIGGER. The application enforces owner scope. SQL row-level isolation is not claimed.
- npm ls --all exited 0. ESLint with zero warning tolerance, tsc --noEmit and Next.js 16.5.3 production build succeeded. All seven static pages generated. The build included /library. The Git-visible and built-file private-value scan passed using `python tests/check_private.py`.
- Earlier Stage 3 Playwright runs with Edge exercised the built Next.js application on 127.0.0.1:3000, FastAPI on 8000 and biblion_test. auth-check.mjs passed registration, rejected and valid login, account reload, mobile width, logout and interrupted network checks. library-check.mjs passed with a fixture transport and with --live. The controlled run also covered conflicting dates and the pagination regression. The live screenshot stays in .local/library-stage3.png.
- Two live browser runs each made one Open Library ISBN request, followed by a cache hit. The observed HTTP 200 responses took 1.14 and 1.11 seconds including validation. Three additional direct adapter searches covered title, author and work. Results are observations from this run and can change. Only Open Library was contacted for live book data. Google Books was tested with mock transport only.
- **Sarvam usage attributable to these changes and checks was zero requests and zero credits.** Runtime configuration registers only Open Library for metadata. Source inspection found no Sarvam calls in backend or frontend/app. No account billing statement was accessed, so unrelated account activity is unknown.
- The local application servers and private PostgreSQL cluster were stopped after testing. Synthetic test rows remain in the test database. No paid service, ingestion or later-stage workflow was started.

## Supplementary acceptance matrix

Section 34 wording supplied by the owner. E references map to the independent evidence register below. The official frozen gate is evaluated separately above.

| ID | Acceptance criterion | Result | Verification, reference and scope |
|---|---|---|---|
| S3-01 | All four frozen Stage 0 documents unchanged | PASS | E50 and integrity table. All four SHA-256 values match REPO_AUDIT. |
| S3-02 | All 21 roadmap stages preserved | PASS | PROJECT_SCOPE stage numbers 0-20 and names equal the first 21 ACCEPTANCE_CRITERIA rows. |
| S3-03 | All 20 functional modules preserved | PASS | MODULE_REGISTRY headings M01-M20 intact. REQUIREMENTS contains 78 distinct FR and 40 NFR identifiers. |
| S3-04 | Official Stage 3 requirement traceability documented | PASS | Frozen gate table below maps FR-M04-001, 003 and 005 by stage. |
| S3-05 | Existing Stage 2 functionality preserved | PASS | E49, test_identity.py and prior auth-check.mjs cover registration, sessions, CSRF, logout and denial. |
| S3-06 | Official metadata provider documentation audited | PASS | Provider report links official Open Library and Google references reviewed 2026-12-27. |
| S3-07 | Provider authentication and access requirements documented | PASS | Provider report documents public access, application identification and Google credentials. |
| S3-08 | Provider usage and storage restrictions documented | PASS | Provider report covers limits, attribution, retention, fees and third-party rights. |
| S3-09 | Canonical metadata model implemented | PASS | Domain models and schema contract specify validated Edition, Manual and View fields. E14-E15. |
| S3-10 | Authorized provider adapters implemented | PASS | E45 and provider report. Both adapters implemented. Only Open Library active. |
| S3-11 | Book title search operational | PASS | E01 live title query returned 12 editions. |
| S3-12 | Title and author search operational | PASS | E12 query bounds, E02 live author and E03/E13 combined Tamil title and author fixture. Combined mode tested deterministically. |
| S3-13 | ISBN search operational | PASS | E05 live ISBN and E11 rejection of unconfirmed claims. |
| S3-14 | ISBN-10 and ISBN-13 validation verified | PASS | E06, E07, E08, E09, E10 include X, 979, malformed values and conversion. |
| S3-15 | Deterministic search ranking verified | PASS | E16 and E20. test_reconciliation checks reversed input ordering and result cap. |
| S3-16 | Edition identity handling verified | PASS | E04, E17 and E22 distinguish work from selected edition. |
| S3-17 | Distinct editions incorrectly merged: zero in tested fixtures | PASS | E17 and test_reconciliation verify all five distinct IDs retained after removing one duplicate. Zero false merges in that fixture. |
| S3-18 | Metadata conflicts handled transparently | PASS | E18-E19 and E23 show alternatives and persisted warnings. |
| S3-19 | Unknown metadata preserved without fabrication | PASS | E14-E15 and E27 verify missing fields and unsupported dates. |
| S3-20 | Source provenance retained | PASS | E21, E22, E28 verify selected snapshot and exact source URL. |
| S3-21 | Metadata cache behavior verified | PASS | E38-E39 verify a live hit, concurrent reuse, expiry and scoped tickets. |
| S3-22 | Provider timeouts and rate limits handled | PASS | E39-E41 and E43 cover throttling, timeout and backoff with controlled failures. |
| S3-23 | Partial provider failures handled | PASS | E40 uses a simulated failing source alongside a successful one. Runtime has one source. |
| S3-24 | Authorized database schema extension implemented | PASS | E46-E47 and DATABASE_SCHEMA document revision 0002_library. |
| S3-25 | Migration upgrade, downgrade and reapplication verified | PASS | E46 and test_migration_cycle exercise upgrade, rollback and reapplication on migration_test only. |
| S3-26 | Existing identity records preserved during migration | PASS | test_migration_cycle compares all columns of a seeded user and session before and after each library transition. |
| S3-27 | Database constraints and duplicate prevention verified | PASS | E33 and E47 exercise uniqueness, foreign key and all four checks. |
| S3-28 | Restricted database privileges preserved | PASS | E48 confirms least privilege on both persistent runtime roles. |
| S3-29 | Manual book entry works without external provider access | PASS | E25 uses Search with zero providers after a 503. |
| S3-30 | Manual book entry works without uploaded files | PASS | E24-E26 use title-only JSON and reject file fields. |
| S3-31 | FR-M04-003 Stage 3 responsibility satisfied | PASS | E25-E26 meet the Stage 3 manual fallback requirement. |
| S3-32 | Manual records have stable identity for Stage 4 | PASS | test_private_library compares persisted manual view including UUID after catalog replacement. Future linkage remains locked. |
| S3-33 | Authenticated personal library operational | PASS | E29 and E34 verify denial and authenticated persistence. |
| S3-34 | Multiple independent books can be saved | PASS | E34-E35 cover two books and a 26-book pagination workflow. |
| S3-35 | Cross-user book isolation verified | PASS | E30, E31, E32, E33 exercise two principals, tickets, detail, lists and duplicate scope. |
| S3-36 | Book-search frontend operational | PASS | E05, E36, E37, E38 cover live search, mobile width and fixture error states. |
| S3-37 | Edition-selection frontend operational | PASS | E22-E23 exercise explicit selection and warnings. |
| S3-38 | Manual entry frontend operational | PASS | E26-E27 verify manual form and unknown author. |
| S3-39 | Persisted library reload and relogin verified | PASS | E34 verifies reload and sign-in using real storage. |
| S3-40 | Actual browser workflow verified | PASS | E34-E38 and execution record document prior Edge runs with production Next.js and FastAPI. |
| S3-41 | Provider configuration and secret handling verified | PASS | E45, test_google_fixture_only, .env.example and check_private.py verify inactive configuration, synthetic header handling and private-value checks. |
| S3-42 | SSRF and untrusted metadata protections verified | PASS | E41, E42, E43, E44 verify destination rejection, redirect handling and malformed, oversized and timeout cases. Fixed URLs in providers.py. |
| S3-43 | Required automated tests passing | PASS | E49 and final regression record cover all 60 tests. |
| S3-44 | Backend and frontend quality checks passing | PASS | E49 and final regression record cover Ruff, ESLint, TypeScript and build. |
| S3-45 | Required documentation and evaluation evidence completed | PASS | Documentation reconciliation table and E01-E50 below. |
| S3-46 | Live provider verification status accurately reported | PASS | E01-E05, E38 and E45 distinguish live Open Library from fixture-only Google. |
| S3-47 | Zero unauthorized paid API usage | PASS | E50 and usage record. No paid requests or credentials provisioned. |
| S3-48 | No unauthorized later-stage functionality implemented | PASS | E24, E50 and route inventory in API_CONTRACTS. No later-stage runtime additions. |
| S3-49 | No fabricated book metadata or verification evidence | PASS | E14-E15 and E27 verify unknowns. Provider report labels synthetic and live evidence separately. |
| S3-50 | Stage 4 remains locked | PASS | E50 and README. No Stage 4 authorization or implementation. |

## Mandatory documentation reconciliation

| File | Required coverage and location | Status |
|---|---|---|
| [BOOK_METADATA_ARCHITECTURE.md](BOOK_METADATA_ARCHITECTURE.md) | Request flow and ownership includes Mermaid sequence. Provider adapter and normalization covers search and manual input. Ranking and edition resolution explains identity. Cache and failure handling covers state. | Present |
| [METADATA_PROVIDER_REPORT.md](METADATA_PROVIDER_REPORT.md) | Dated official sources, provider capabilities, configured status, credentials, API limits, usage, price conditions, storage, attribution, mock and live evidence and limitations. | Present |
| [METADATA_SCHEMA_AND_PROVENANCE.md](METADATA_SCHEMA_AND_PROVENANCE.md) | Canonical fields and validation, ISBN conversion, work and edition identity, conflicts, missing values, attribution, manual ownership and future stable ID contract. | Present |
| STAGE_03_VALIDATION.md | Frozen and supplementary traceability, commands, results, fixture register, security, migrations, browser runs, live evidence, limits and integrity. | Present |
| [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md) | Stage 3 flow, sequence and active source. | Updated |
| [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) | Library schema, privileges and seeded identity preservation. | Updated |
| [API_CONTRACTS.md](API_CONTRACTS.md) | Six authenticated routes, errors, candidate and persistent identifiers. | Updated |
| [DEPENDENCY_REGISTER.md](DEPENDENCY_REGISTER.md) | Runtime dependencies and dormant Google adapter. | Updated |
| [README.md](../README.md) | Setup, status, references and locked stages. | Updated |
| [.env.example](../.env.example) | Inactive Google placeholder, contact and bounded cache TTL. | Updated |
| [BOOK_METADATA_ACQUISITION.md](BOOK_METADATA_ACQUISITION.md) | Existing operations and Edge instructions referenced without duplicating setup. | Reused |

## Reproduction and limits

From the root with the README virtual environment active and private cluster running, use the following PowerShell commands. The migration cycle resets only the disposable migration_test database.

```powershell
python -m pytest -q --tb=short
ruff check backend tests
ruff format --check backend tests
python -m pip check
foreach ($target in 'dev','test','migration_test') {
  alembic -c backend/alembic.ini -x target=$target current
}
Set-Location frontend
npm.cmd run lint
npm.cmd run typecheck
npm.cmd ls --all
npm.cmd run build
Set-Location ..
python tests/check_private.py
Get-FileHash ACCEPTANCE_CRITERIA.md,MODULE_REGISTRY.md,PROJECT_SCOPE.md,REQUIREMENTS.md
```

Prior browser commands were `node auth-check.mjs`, `node library-check.mjs` and `node library-check.mjs --live` from frontend using the [test harness instructions](BOOK_METADATA_ACQUISITION.md). This targeted closure changed documentation, environment comments and test assertions only. It reused prior browser and live results without issuing further provider API requests.

The original register below is numbered E01-E50 in its original order. E references identify observations, not additional requirements. Source configuration, authentication, pricing uncertainty, legacy ISBN endpoint and storage limits are detailed in the [provider report](METADATA_PROVIDER_REPORT.md). Cache limits are per process. Cross-user enforcement is application-level. Fixtures establish behavior only for the cases tested. No future document linkage is claimed.

## Independent evidence register

Test names refer to [catalog](../tests/test_catalog.py), [identity and library](../tests/test_identity.py), [database](../tests/test_database.py) and [Edge](../frontend/library-check.mjs). The live checks use [the test harness](../tests/browser_catalog.py) and [provider adapter](../backend/catalog/providers.py).

| Ref | Check | Observed evidence |
|---|---|---|
| E01 | Title search | Live Pride and Prejudice returned 12 candidates including OL50444320M. |
| E02 | Author search | Live Jane Austen returned 12 candidates including OL33768650M. |
| E03 | Combined search | test_title_author_unicode_pagination verified both Tamil fields sent. |
| E04 | Work expansion | Live OL66554W returned 12 records including OL49198652M and OL49836838M. |
| E05 | Exact ISBN | Live 9780141439518 returned one matching edition, HTTP 200. |
| E06 | ISBN-10 conversion | test_conversion checked 0306406152 to 9780306406157. |
| E07 | Check digit X | test_conversion covered 080442957X. |
| E08 | 979 handling | test_conversion confirmed no ISBN-10 equivalent for 9791090636071. |
| E09 | Malformed identifiers | test_bad_isbn rejected eight invalid inputs. |
| E10 | Invalid API input | test_private_library received 422 for 0141439514. |
| E11 | Unconfirmed identifier | test_exact_lookup rejected contradictory source identifiers. |
| E12 | Search bounds | test_bounds rejected seven invalid combinations. |
| E13 | Unicode and pagination | test_title_author_unicode_pagination checked page 2 and Tamil language normalization. |
| E14 | Date precision | test_unknown_dates_and_destinations checked year, free-form date and invalid leap day. |
| E15 | Unknown metadata | Same test kept absent pages, cover, description and ISBN null. |
| E16 | Ranking | test_reconciliation tested ISBN and author preference and stable ordering. |
| E17 | Deduplication | test_reconciliation reduced six observations to five. |
| E18 | Ambiguous ISBN fields | test_reconciliation left canonical ISBN empty with a warning. |
| E19 | Competing claims | test_private_library retained 435 pages and alternative 440. |
| E20 | Result bound | test_reconciliation limited 20 records to 12. |
| E21 | Source provenance | test_private_library compared the entire saved snapshot with its candidate except ID. |
| E22 | Explicit selection | Edge selected OL2M and checked its exact source link. |
| E23 | Conflict display | Edge verified conflict warning before and after save. |
| E24 | Content boundary | Library routes reviewed, no text retrieval. test_private_library rejected file and text fields. |
| E25 | Manual fallback | test_private_library created a record after HTTP 503 with zero providers configured. |
| E26 | Minimal manual form | Edge saved Private browser fixture with title alone. |
| E27 | Unknown author | Edge showed Author unknown after reload. |
| E28 | Forged fields | test_private_library rejected owner, origin, source URL and altered selection. |
| E29 | Anonymous denial | test_private_library checked 401 on all three POST routes and list. |
| E30 | Foreign selection | test_private_library received 404 for another account's ticket. |
| E31 | Foreign records | test_private_library checked 404 for both saved origins. |
| E32 | List isolation | test_private_library compared both readers' lists independently. |
| E33 | Duplicate policy | test_private_library saw 409 on repeated selection and equivalent ISBN, 201 for second owner. |
| E34 | Persistence | Edge verified two saved records after reload and sign-in. |
| E35 | Library pagination | Edge seeded 23 extra rows, saved from page two and recovered 24 first-page rows. |
| E36 | Mobile layout | Edge checked body width at 390 by 844. |
| E37 | Empty and unavailable states | Edge exercised no results and HTTP 500 fixture responses. |
| E38 | Live cache | Second ISBN search reported openlibrary cached with the one-request guard. |
| E39 | Ticket expiry and cache isolation | test_cache_and_tickets covered concurrent hits, expiry, throttling and distinct owners. |
| E40 | Source backoff | test_partial_failure_and_backoff confirmed one source request across two searches. |
| E41 | HTTP failure mapping | test_errors exercised seven status codes including redirect and rate limit. |
| E42 | Response bounds | test_bad_data rejected malformed and oversized responses. |
| E43 | Network failures | test_network simulated connection and read timeout failures. |
| E44 | Destination limits | test_unknown_dates_and_destinations rejected a loopback URL and invalid edition key. |
| E45 | Google adapter only | test_google_fixture_only checked missing configuration and simulated response. No live Google test. |
| E46 | Migrations | test_migration_cycle passed upgrade, drift check, downgrade, re-upgrade and drift check. |
| E47 | Schema enforcement | test_library_schema inspected identifiers and indexes and exercised four checks and foreign key. |
| E48 | Runtime privileges | test_runtime_permissions verified dev and test library SELECT and INSERT grants and five denied operations. |
| E49 | Regression | 60 tests, Ruff, pip, npm tree, ESLint, TypeScript, production build and Edge workflows succeeded. |
| E50 | Scope and cost | Four hashes matched REPO_AUDIT. No Sarvam requests in this work. Stages 4-20 stayed locked. |

## Integrity and reproduction

SHA-256 compared before and after with [the repository audit](REPO_AUDIT.md).

| Frozen file | SHA-256 |
|---|---|
| ACCEPTANCE_CRITERIA.md | 12256F5FA06975BB4283FC20B9742B11D67C86872ED0A29615DDBF5D46486720 |
| MODULE_REGISTRY.md | 6C54EFCF30A3C41DA4607C53A83431C5162F45B9D3B6FF6FDB713105DC865890 |
| PROJECT_SCOPE.md | BA78153D15CAF73BDBFF559B5F53DB66E82640B5B7C930288D0AB8A445D75177 |
| REQUIREMENTS.md | 24367857340F297193260DA35448C35E5D2D4D106BD86DE65729F9BE85B10AD1 |

Use the [README](../README.md) for startup, migrations and regression commands. See [metadata operations](BOOK_METADATA_ACQUISITION.md) for Edge reproduction, limits and provider policy. Design references include [architecture](SYSTEM_ARCHITECTURE.md), [API](API_CONTRACTS.md), [database](DATABASE_SCHEMA.md), [security](AUTHENTICATION_SECURITY.md) and [dependencies](DEPENDENCY_REGISTER.md).
