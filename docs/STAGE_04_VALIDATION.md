# Stage 4 completion report | 2026-12-27

## A. Executive summary
PASS for local Stage 4. No mandatory blockers. The workspace already contained much of the implementation. This review strengthened validation, metadata, consent, provider safeguards and verification. No deployment or live provider use.

## B. Baseline preservation
Get-FileHash before and after work matched the approved SHA-256 values.

| Document | Approved SHA-256 |
|---|---|
| PROJECT_SCOPE.md | BA78153D15CAF73BDBFF559B5F53DB66E82640B5B7C930288D0AB8A445D75177 |
| REQUIREMENTS.md | 24367857340F297193260DA35448C35E5D2D4D106BD86DE65729F9BE85B10AD1 |
| MODULE_REGISTRY.md | 6C54EFCF30A3C41DA4607C53A83431C5162F45B9D3B6FF6FDB713105DC865890 |
| ACCEPTANCE_CRITERIA.md | 12256F5FA06975BB4283FC20B9742B11D67C86872ED0A29615DDBF5D46486720 |

21 stages, 20 modules, 78 functional and 40 non-functional requirements (118 total), 36 edge cases and 22 evaluation categories preserved. All 60 earlier tests passed separately and within the final suite.

## C. Architecture
The library submits a PDF, EPUB, JPEG or PNG to FastAPI. Inspection precedes the atomic PostgreSQL queue insert. A local worker claims the job and runs bounded child processes. Completion, review, confirmation, failure and cancellation persist across sessions. External processing requires a separate action.

## D. Storage
Owner and book constrain the private BYTEA original. test_attachment compared SHA-256 with uploaded bytes and retrieved the original. File limit 5 MiB, 32 pages or spine items and 12 MP per photo. Stale running claims fail after four minutes. Explicit retries allow up to three started attempts.

## E. Extraction
PyMuPDF reads native blocks. Weak nonblank pages and photos use RapidOCR CPU. EPUB uses bounded ZIP and XML parsing in spine order. Short English and English/French OCR examples passed. Tamil was verified in EPUB text only.

## F. Akshar
The [contract audit](SARVAM_AKSHAR_INTEGRATION.md) covers authenticated multipart submission, status polling and JSON results. Synthetic HTTPX tests exercised successful and rejected responses, malformed data, provider errors, recovery and timeouts. Consent must specify a location. No live key, spend authorization or verified account terms. Retention guidance conflicts.

## G. Validation
Coverage, location order, repeated text, invalid characters, weak text, OCR confidence below 0.83, blank candidates and layout hazards inform acceptance or review. Missing or duplicate anchors fail validation. Corrections add evidence without deleting raw text. Unknown printed numbers remain null.

## H. Evaluation
[Results by file and time](DOCUMENT_EXTRACTION_EVALUATION.md) cover 12 generated files, 16/16 correct locations, 8 accepted and 8 review. Fourteen of 15 labeled units matched after whitespace normalization. The columns example had CER 0.186 and WER 0.5. Blank unscored. No provider comparison.

## I. Database
0003_documents extends library_books with a unique owner and ID pair. documents references that pair. parse_usage survives document deletion. Runtime privileges restrict original edits and ledger deletion. Disposable rollback and reapplication preserved seeded identities, sessions and library data. Edge verified one unchanged book UUID for FR-M04-003.

## J. Browser
Edge via Playwright at 390 by 844 exercised anonymous denial, registration, library creation, invalid extension, queued upload, two-location preview, consent cancellation and disabled spending, transcription, intentional failure, reload, sign-out, 401 and sign-in. Catalog responses used fixtures. Local parsing used the real worker.

## K. Security
[Threat, control and evidence matrix](DOCUMENT_INGESTION_SECURITY.md) covers cross-owner requests, forged references, resource exhaustion, active content and sensitive logs. Child processes retain OS privileges. Database administrators are trusted. Logical deletion cannot purge historical backups.

## L. Usage
[Ledger and proposal](STAGE_04_API_BUDGET.md) separate evaluation, browser and pytest activity. Zero live creation, upload, start, poll, retrieval, retry or external page operations. Estimated incremental charge INR 0. No pending reservations or ambiguous live requests. Account debits, conversion and balance unverified. The 450 reserve was untouched by this work.

## M. File inventory
The repository has no tracked baseline for distinguishing every new file from a prior edit. The Stage 4 paths and responsibilities follow. Braces enumerate files in the same directory.

- backend/ingestion/{__init__,api,worker,sandbox}.py handles packaging, routes, queue and child limits.
- backend/ingestion/{extract,epub,quality}.py handles routing, metadata and source validation.
- backend/ingestion/{akshar,schema_v1}.py provides the adapter, ledger and versioned tables.
- backend/{main.py,models.py,requirements.txt} and backend/alembic/versions/0003_documents.py integrate routing, metadata, dependencies and migration.
- frontend/app/library/{page,documents}.tsx provides attachment and verification.
- tests/{test_database,test_documents,test_parse,evaluate_documents}.py and frontend/document-check.mjs cover migration, ingestion, simulated provider, evaluation and Edge.
- Documentation and configuration appear in O. Generated private fixtures and screenshot stay under .local/stage4-fixtures.

## N. Verification
All final commands below exited 0. No failures, skips or outstanding build warnings.

- python -m pytest -q tests/test_foundation.py tests/test_identity.py tests/test_database.py tests/test_catalog.py --tb=short (60 passed in 26.83 s)
- python -m pytest -q --tb=short (93 passed in 42.58 s)
- ruff check backend tests, ruff format --check backend tests, python -m pip check
- python -m tests.evaluate_documents
- alembic -c backend/alembic.ini -x target=TARGET current and check for dev, test and migration_test (head 0003_documents and no drift)
- From frontend, npm ls --all, npm run lint, npm run typecheck, npm run build
- From frontend, node auth-check.mjs, node library-check.mjs, node document-check.mjs

## O. Documentation reconciliation
All Markdown paths here are relative to docs except the root files.

- [DOCUMENT_INGESTION_ARCHITECTURE.md](DOCUMENT_INGESTION_ARCHITECTURE.md) covers components, sequence, routing, recovery and worker lifecycle.
- [DOCUMENT_SCHEMA_AND_PROVENANCE.md](DOCUMENT_SCHEMA_AND_PROVENANCE.md) covers storage, schema version, checksums, identity and anchors.
- [SARVAM_AKSHAR_INTEGRATION.md](SARVAM_AKSHAR_INTEGRATION.md) covers official sources, workflow, consent, limits and fixture status.
- [STAGE_04_API_BUDGET.md](STAGE_04_API_BUDGET.md) covers authorization, reserve, request limits, ledger and costs.
- [DOCUMENT_EXTRACTION_EVALUATION.md](DOCUMENT_EXTRACTION_EVALUATION.md) covers references, coverage, timings, thresholds and limitations.
- [DOCUMENT_INGESTION_SECURITY.md](DOCUMENT_INGESTION_SECURITY.md) covers threats, controls, evidence and remaining risks.
- STAGE_04_VALIDATION.md records execution and acceptance here.
- SYSTEM_ARCHITECTURE.md, DATABASE_SCHEMA.md, API_CONTRACTS.md, DEPENDENCY_REGISTER.md and PROVIDER_CAPABILITY_REPORT.md record integration, tables, routes, dependencies and service boundaries. Root README.md and .env.example cover setup and disabled defaults.

## P. Official frozen Stage 4 acceptance
PASS. [Frozen criterion](../ACCEPTANCE_CRITERIA.md) requires traceable authorized PDF, EPUB and photo samples, failure handling and same-record linkage. FR-M04-002 passed native and reflow tests. FR-M04-003 passed the single-book Edge assertion and duplicate attachment checks. FR-M04-004 passed JPEG and PNG OCR checks. FR-M04-005 passed edition linkage, chapter, location and evidence checks. The browser showed failed extraction for the deliberately over-limit output. Live Akshar verification is optional.

### Supplementary acceptance
Test scripts are under tests except document-check.mjs under frontend. Documentation names refer to Markdown files under docs.

| Gate | Criterion | Result | Evidence | Test or check / reference | Limitation |
|---|---|---|---|---|---|
| S4-01 | All four frozen Stage 0 documents unchanged | PASS | SHA-256 matched all four approved digests | Specification and source review / this report | Local scope |
| S4-02 | All 21 roadmap stages preserved | PASS | Scope unchanged, stages 0 through 20 | Specification and source review / this report | Local scope |
| S4-03 | All 20 approved modules preserved | PASS | Registry unchanged M01 through M20 | Specification and source review / this report | Local scope |
| S4-04 | Stage 4 requirement traceability documented | PASS | FR-M04-002 through 005 mapped below | Specification and source review / this report | Local scope |
| S4-05 | Existing Stage 2 and Stage 3 functionality preserved | PASS | Identity and catalog suites plus Edge passed | Regression commands / DEPENDENCY_REGISTER | Windows only |
| S4-06 | Required dependencies pinned and compatibility documented | PASS | pip check and npm dependency tree clean | Regression commands / DEPENDENCY_REGISTER | Windows only |
| S4-07 | Secure authenticated document upload operational | PASS | test_attachment and Edge received queued response | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-08 | Actual file-type and integrity validation verified | PASS | test_reject_file and test_damaged rejected invalid bytes | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-09 | Upload and processing resource limits enforced | PASS | test_damaged checked dimensions and page caps | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-10 | Unsafe archive and path-traversal inputs rejected | PASS | test_archive rejected unsafe ZIP members | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-11 | Private document storage operational | PASS | test_attachment owner-only retrieval from BYTEA | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-12 | Original document checksum preserved | PASS | test_attachment original round trip and SQL digest check | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-13 | Existing book identity preserved during attachment | PASS | Returned book ID equals original UUID | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-14 | FR-M04-003 Stage 4 responsibility satisfied | PASS | Saved manual entry survives upload and login | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-15 | Unnecessary duplicate book creation prevented | PASS | Exactly one book after attachment | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-16 | Native PDF extraction operational | PASS | Clean two-page native sample exact | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-17 | Authorized EPUB extraction operational | PASS | Two spine items including Tamil text | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-18 | Local OCR operational for verified supported inputs | PASS | Five short OCR references matched | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-19 | Mixed native-text and scanned-page handling verified | PASS | Mixed file routed second page to OCR | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-20 | Deterministic document routing operational | PASS | test_extraction checked native, weak and blank paths | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-21 | Routing reasons recorded | PASS | Review warnings recorded on complex samples | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-22 | PDF page mapping verified | PASS | test_extraction checked pdf:1 through pdf:4 | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-23 | EPUB structural location mapping verified | PASS | test_reflow verified a then b | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-24 | Unknown physical page mappings not fabricated | PASS | test_reflow asserted null printed labels | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-25 | Raw and normalized extraction provenance preserved | PASS | Raw code indentation and normalized Tamil retained | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-26 | Extraction validation engine operational | PASS | Blank, repeats and low confidence flagged | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-27 | Missing and duplicate page detection verified | PASS | test_reflow rejected missing and repeated locations | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-28 | Uncertain and failed extraction states preserved | PASS | Review and failed states visible and persistent | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-29 | Complex-content limitations accurately represented | PASS | Column ordering error flagged and measured | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-30 | Sarvam Akshar official documentation audited | PASS | Official Parse contract and retention compared | test_parse.py and contract review / SARVAM_AKSHAR_INTEGRATION | No live job |
| S4-31 | Authorized Akshar adapter implemented | PASS | test_contract simulated one-page flow | test_parse.py and contract review / SARVAM_AKSHAR_INTEGRATION | No live job |
| S4-32 | Provider credential handling verified | PASS | test_budget rejected missing key and test_contract checked logs | test_parse.py and contract review / SARVAM_AKSHAR_INTEGRATION | No live job |
| S4-33 | Provider job-status and result handling verified | PASS | test_results and test_contract checked response shape | test_parse.py and contract review / SARVAM_AKSHAR_INTEGRATION | No live job |
| S4-34 | Provider failures and bounded retries verified | PASS | test_uncertain exercised timeout and HTTP errors | test_parse.py and contract review / SARVAM_AKSHAR_INTEGRATION | No live job |
| S4-35 | External content authorization enforced | PASS | Cancel then explicit consent checked separately from local permission | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-36 | Default-deny paid execution enforced | PASS | Accepted dialog still produced disabled response | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-37 | Stage budget and protected reserve controls verified | PASS | test_budget rejected reserve breach and invalid caps | test_parse.py / STAGE_04_API_BUDGET | Simulated spend |
| S4-38 | Cost reservation and concurrent usage controls verified | PASS | Two competing reservations yielded one winner | test_parse.py / STAGE_04_API_BUDGET | Simulated spend |
| S4-39 | Usage ledger and unknown-charge handling verified | PASS | test_uncertain preserved ambiguous exposure | test_parse.py / STAGE_04_API_BUDGET | Simulated spend |
| S4-40 | Duplicate paid-job prevention and recovery tested | PASS | Recovery reused a job with bounded calls | test_parse.py / STAGE_04_API_BUDGET | Simulated spend |
| S4-41 | Live Akshar verification status accurately reported | PASS | No live request or invoice verification | test_parse.py and contract review / SARVAM_AKSHAR_INTEGRATION | No live job |
| S4-42 | Persistent ingestion job lifecycle operational | PASS | test_attachment exercised queue, cancellation and retry | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-43 | Interrupted processing recovery verified | PASS | Stale claim recovery exercised in test_attachment | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-44 | Authorized database schema extension implemented | PASS | 0003_documents at head on three targets | test_database.py / DATABASE_SCHEMA | Disposable rollback only |
| S4-45 | Migration upgrade, downgrade and reapplication verified | PASS | Disposable rollback and upgrade passed | test_database.py / DATABASE_SCHEMA | Disposable rollback only |
| S4-46 | Existing identity and library records preserved | PASS | Seeded identity, session and library compared across revisions | test_database.py / DATABASE_SCHEMA | Disposable rollback only |
| S4-47 | Database constraints and restricted privileges verified | PASS | test_attachment checked forbidden updates and forged FK | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-48 | Cross-user document and extraction isolation verified | PASS | Second account denied document and actions | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-49 | Private storage access controls verified | PASS | Private original denied across accounts | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-50 | Credential and sensitive-content disclosure protections verified | PASS | caplog checks for source and provider secrets | test_documents.py / DOCUMENT_INGESTION_SECURITY | Private installation |
| S4-51 | Document attachment frontend operational | PASS | File picker and authenticated upload passed | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-52 | Actual ingestion status displayed | PASS | Queued response followed by review and completion | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-53 | Extraction-validation preview operational | PASS | Verified two source locations and saved correction | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-54 | External processing authorization workflow verified | PASS | Cancel and disabled authorization branches exercised | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-55 | Real browser ingestion workflow verified | PASS | Edge at 390 by 844 passed relogin and mobile checks | document-check.mjs / DOCUMENT_INGESTION_ARCHITECTURE | Edge and synthetic data |
| S4-56 | Extraction evaluation fixtures documented | PASS | Twelve generated fixtures with literal references | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-57 | Extraction quality and coverage measured where ground truth exists | PASS | Sixteen anchors checked and fifteen text labels scored | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-58 | No fabricated extraction accuracy or source content | PASS | Blank unscored and reading-order miss disclosed | evaluate_documents.py and test_documents.py / DOCUMENT_EXTRACTION_EVALUATION | Small reused corpus |
| S4-59 | Existing regression tests preserved and mandatory tests passing | PASS | 93 tests passed including original 60 | Regression commands / DEPENDENCY_REGISTER | Windows only |
| S4-60 | Backend and frontend quality checks passing | PASS | Ruff, ESLint, TypeScript and production build passed | Regression commands / DEPENDENCY_REGISTER | Windows only |
| S4-61 | All mandatory Stage 4 documentation completed | PASS | Documentation inventory below | Specification and source review / this report | Local scope |
| S4-62 | Official frozen Stage 4 acceptance criteria reconciled | PASS | Frozen acceptance checked separately below | Specification and source review / this report | Local scope |
| S4-63 | Zero unauthorized paid API usage | PASS | No live dispatch and both ledgers empty | test_parse.py / STAGE_04_API_BUDGET | Simulated spend |
| S4-64 | No unauthorized later-stage functionality implemented | PASS | Source review limited to ingestion and supporting changes | Specification and source review / this report | Local scope |
| S4-65 | Stage 5 remains locked | PASS | Stage 5 remains locked by owner approval rule | Specification and source review / this report | Local scope |

## Q. Limitations
Local ingestion and validation complete. Optional live Parse behavior, billing, retention and provider accuracy remain unverified. Complex layouts require review. No mandatory blocker found. Reading, retrieval, planning and later intelligence features remain deferred.

## R. Control
Stage 4 — Hybrid Document Ingestion has concluded with status PASS. Stage 5 remains locked. Awaiting explicit project-owner approval.
