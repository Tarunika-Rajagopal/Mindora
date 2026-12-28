# Stage 7 | Digital Reader and Physical Reading Tracker

## Approved checklist

### Baseline and project control

| ID | Acceptance criterion |
|---|---|
| S7-01 | All four frozen Stage 0 documents unchanged |
| S7-02 | All 21 roadmap stages preserved |
| S7-03 | All 20 approved modules preserved |
| S7-04 | All 118 approved requirements preserved |
| S7-05 | Exact official Stage 7 requirement traceability documented |
| S7-06 | Existing 143 backend tests preserved |
| S7-07 | Existing Stage 2 through Stage 6 functionality preserved |
| S7-08 | Non-destructive pre-implementation baseline inventory captured |
| S7-09 | Existing migrations and provider ledgers preserved |
| S7-10 | Reader dependencies pinned and compatibility documented |

### Secure resources and PDF reader

| ID | Acceptance criterion |
|---|---|
| S7-11 | Authenticated reading-resource selection operational |
| S7-12 | Authorized private file access verified |
| S7-13 | Unauthorized document access rejected |
| S7-14 | Actual PDF page rendering operational |
| S7-15 | PDF page navigation operational |
| S7-16 | Valid page jumping and boundary checks verified |
| S7-17 | PDF zoom or supported display controls operational |
| S7-18 | Actual PDF page count accurately represented |
| S7-19 | Scanned and mixed PDF rendering verified on supported fixtures |
| S7-20 | PDF rendering security and failure handling verified |

### EPUB reader and position persistence

| ID | Acceptance criterion |
|---|---|
| S7-21 | Actual EPUB content rendering operational |
| S7-22 | EPUB spine and chapter navigation verified |
| S7-23 | Stable EPUB structural locations supported |
| S7-24 | Reflowable EPUB page numbers not fabricated |
| S7-25 | Unsafe EPUB active content and external-resource controls verified |
| S7-26 | PDF reading-position persistence operational |
| S7-27 | EPUB reading-position persistence operational |
| S7-28 | Reading positions restored after refresh and relogin |
| S7-29 | Document-version and stale-position safeguards verified |
| S7-30 | Navigation distinguished from confirmed reading |

### Physical tracking and progress validation

| ID | Acceptance criterion |
|---|---|
| S7-31 | Physical reading progress entry operational |
| S7-32 | Physical reading works without an uploaded file |
| S7-33 | Physical reading range semantics documented and verified |
| S7-34 | Self-reported progress correctly identified |
| S7-35 | Invalid page ranges rejected |
| S7-36 | Unknown workload handled without fabrication |
| S7-37 | Authorized progress event validation operational |
| S7-38 | Progress event idempotency verified |
| S7-39 | Concurrent duplicate submissions handled safely |
| S7-40 | Progress correction workflow verified |

### Unified progress and coverage

| ID | Acceptance criterion |
|---|---|
| S7-41 | Compatible digital and physical progress associations verified |
| S7-42 | Edition identity checked before progress reconciliation |
| S7-43 | PDF file pages distinguished from printed book pages |
| S7-44 | Unknown cross-format mappings not fabricated |
| S7-45 | Incompatible editions prevented from sharing coverage |
| S7-46 | Overlapping reading ranges counted only once |
| S7-47 | Re-reading distinguished from unique reading coverage |
| S7-48 | Non-contiguous reading coverage preserved |
| S7-49 | Completion percentage calculated from valid measurable coverage |
| S7-50 | Partial-document completion distinguished from full-book completion |

### Reading pace and planner integration

| ID | Acceptance criterion |
|---|---|
| S7-51 | Authorized duration observations supported |
| S7-52 | Self-reported and observed activity durations distinguished |
| S7-53 | Pace calculations mathematically verified |
| S7-54 | Invalid and insufficient pace evidence rejected or identified |
| S7-55 | Reading activity not misrepresented as comprehension |
| S7-56 | Remaining workload calculated from validated compatible coverage |
| S7-57 | Stage 6 planner integration operational |
| S7-58 | Non-contiguous progress not misrepresented as continuous completion |
| S7-59 | Progress-driven schedule revision respects existing confirmation controls |
| S7-60 | Infeasible revisions preserve the existing confirmed plan |

### Persistence and security

| ID | Acceptance criterion |
|---|---|
| S7-61 | Independent progress maintained for multiple books |
| S7-62 | Cross-device server-backed progress persistence verified |
| S7-63 | Authorized Stage 7 database schema implemented |
| S7-64 | Migration upgrade, isolated downgrade and reapplication verified |
| S7-65 | Existing user, library, document and plan records preserved |
| S7-66 | Database constraints and restricted privileges verified |
| S7-67 | Transaction integrity and event consistency verified |
| S7-68 | Cross-user reading-position and progress isolation verified |
| S7-69 | Cross-user pace and replanning access denied |
| S7-70 | Private storage, cache and credential protections verified |

### API and frontend

| ID | Acceptance criterion |
|---|---|
| S7-71 | Validated versioned reader and progress API contracts implemented |
| S7-72 | Actual PDF-reader frontend operational |
| S7-73 | Actual EPUB-reader frontend operational |
| S7-74 | Physical reading tracker frontend operational |
| S7-75 | Unified progress and remaining-workload display operational |
| S7-76 | Mapping limitations clearly communicated |
| S7-77 | Actual progress correction and revision workflow verified |
| S7-78 | Mobile and desktop reader layouts verified |
| S7-79 | Browser interruption and safe progress retry verified |
| S7-80 | Complete actual browser reading workflow verified |

### Evaluation and certification

| ID | Acceptance criterion |
|---|---|
| S7-81 | Reproducible reader and progress evaluation fixtures documented |
| S7-82 | Independent expected progress outcomes verified |
| S7-83 | Reader, coverage and synchronization metrics measured |
| S7-84 | Pace and reader-performance limitations accurately documented |
| S7-85 | All mandatory automated tests and code-quality checks passing |
| S7-86 | All ten mandatory Stage 7 documents completed |
| S7-87 | Official frozen Stage 7 acceptance criteria reconciled |
| S7-88 | Zero unauthorized paid API usage |
| S7-89 | No fabricated reading evidence or unauthorized later-stage implementation |
| S7-90 | Stage 8 remains locked |

## Certification and preservation

PASS within Stage 7 scope. No mandatory blocker identified. Stage 8 is locked. Baseline before source edits comprised 134 Git-visible files including prior migrations. No deletions. Compare SHA-256 against [the inventory](STAGE_07_BASELINE.json). Prior migrations and the four frozen files remain byte-identical. The unchanged specifications preserve 21 stages, 20 modules, 78 functional and 40 nonfunctional requirements, 36 edge cases, 22 evaluation categories and 13 final deliverables.

| Document | Approved SHA-256 |
|---|---|
| PROJECT_SCOPE.md | BA78153D15CAF73BDBFF559B5F53DB66E82640B5B7C930288D0AB8A445D75177 |
| REQUIREMENTS.md | 24367857340F297193260DA35448C35E5D2D4D106BD86DE65729F9BE85B10AD1 |
| MODULE_REGISTRY.md | 6C54EFCF30A3C41DA4607C53A83431C5162F45B9D3B6FF6FDB713105DC865890 |
| ACCEPTANCE_CRITERIA.md | 12256F5FA06975BB4283FC20B9742B11D67C86872ED0A29615DDBF5D46486720 |

## Official acceptance

| Stage or module | Name or range | Frozen criterion |
|---|---|---|
| 7 | Digital Reader and Physical Reading Tracker | Restore digital locations and synchronize physical ranges without duplicate progress. |
| M06 | FR-M06-001–FR-M06-006 | Reopening after resizing restores the same PDF page or EPUB passage on mobile and desktop. |
| M10 | FR-M10-001–FR-M10-004 | Replay an offline session twice and count it once without generating absent page content. |

Stage 7 PASS on Edge restoration and overlap. M06 reader portion PASS on PDF and EPUB restoration at 390×844 and 1280×900. M10 tracking portion PASS on the dropped-response recovery and concurrent identical replay. Physical reading can be entered after reconnecting. No absent content generated. These module ranges span multiple stages. Only the following Stage 7 assignments are certified.

| Requirement | Priority | Stage | Frozen requirement | Frozen check |
|---|---|---|---|---|
| FR-M06-001 | MUST | 7 | Built-in PDF reader. Built-in EPUB reader. Responsive desktop and mobile interface. Page navigation. | Open both formats and navigate on desktop and mobile. |
| FR-M06-002 | MUST | 7 | Reading position persistence. | Reopen the saved position after closing. |
| FR-M06-004 | MUST | 7,8 | Reading session tracking. Progress visualization. | A completed session updates visible progress once. |
| FR-M10-001 | MUST | 7 | Manual reading progress updates. | Accept a valid manual session. |
| FR-M10-003 | MUST | 7 | Start-page and end-page entry. Session duration entry. Physical book edition identification. | Reject reversed ranges, negative time and mismatched editions. |
| FR-M10-004 | MUST | 7 | Duplicate session detection. Reading progress synchronization. Offline reading journey support. | Reconnecting and replaying the same offline entry credits it once. |

M06-001 and 002 use the Edge reader and test_reader. M06-004 covers confirmed sessions and visible coverage only. Later analytics stay locked. M10-001 and 003 use test_events, test_invalid and the physical form. M10-004 uses concurrent replay and the Edge retry after refresh. No durable offline library is implied.

## Execution record

Windows local Python environment and frontend npm scripts. Commands below show exit and elapsed milliseconds, including intermediate failures. Backend baseline python -m pytest -q --tb=short exited 0 with 143 passing in 46.16 s. Disposable database test initially failed on a SQL bind interpretation in seeded JSON. After correcting fixture whitespace six database tests passed in 9.79 s. Alembic upgrade head with -c backend/alembic.ini -x target=dev, test and migration_test individually succeeded. Each current returned 0006_reading (head) and each check reported no new operations. Disposable downgrade and reapplication preserved prior data. test_events verified application privileges, foreign keys and failed-insert rollback.

Focused suite grew from 23 to 26 passing in 15.12 s. Final full suite 169 passed in 60.50 s, zero failures and skips. Ruff clean across 61 files. pip check found no broken requirements. ESLint, typecheck, production build and npm dependency tree succeeded. tests/check_private.py and git check-ignore cover local secrets and ignored screenshots. Dev and test each returned zero parse and insight ledger entries. No paid calls. Local servers stopped.

Browser commands ran from frontend against python -m tests.browser_catalog, python -m backend.ingestion.worker in test mode with spending disabled and the production Next server on loopback. Auth, library, document, insight and planner passed. Initial reader attempts raced ingestion readiness. Polling resolved this. The additional partial fixture initially waited for edition confirmation. The final script explicitly confirms the synthetic excerpt after checking its state. Two subsequent successful workflows included partial-file isolation. Final PDF and EPUB opening samples were 934 and 81 ms. Screenshots are private at .local/stage7/pdf-mobile.png and .local/stage7/epub-desktop.png. See [evaluation](READING_TRACKER_EVALUATION.md) and [security](READING_DATA_SECURITY.md).

```text
command | exit | elapsed
npm run lint | 0 | 5032 ms
npm run typecheck | 0 | 4667 ms
npm run build | 0 | 10469 ms
npm ls --all > $null | 0 | 2116 ms
python -m tests.evaluate_reading | 0 | 6712 ms
node reading-check.mjs | 1 | 51048 ms
node reading-check.mjs | 1 | 19001 ms
node reading-check.mjs | 0 | 23046 ms
ruff check backend tests | 0 | 120 ms
ruff format --check backend tests | 0 | 69 ms
npm run lint | 0 | 4700 ms
python -m pip check | 0 | 2002 ms
npm run typecheck | 0 | 3607 ms
npm run build | 0 | 9386 ms
npm ls --all > $null | 0 | 2566 ms
python -m pytest -q tests/test_reading.py -s --tb=short | 0 | 14076 ms
python -m pytest -q --tb=short | 0 | 52994 ms
alembic -c backend/alembic.ini -x target=dev current | 0 | 2798 ms
alembic -c backend/alembic.ini -x target=dev check | 0 | 2786 ms
alembic -c backend/alembic.ini -x target=test current | 0 | 2993 ms
alembic -c backend/alembic.ini -x target=test check | 0 | 3164 ms
ruff check backend tests | 0 | 96 ms
ruff format --check backend tests | 0 | 65 ms
alembic -c backend/alembic.ini -x target=migration_test current | 0 | 3202 ms
alembic -c backend/alembic.ini -x target=migration_test check | 0 | 3521 ms
python -m pytest -q tests/test_reading.py -s --tb=short | 0 | 17510 ms
python -m pytest -q --tb=short | 0 | 62686 ms
npm run lint | 0 | 5536 ms
node auth-check.mjs | 0 | 6149 ms
node library-check.mjs | 0 | 10683 ms
node document-check.mjs | 0 | 17677 ms
node insight-check.mjs | 0 | 5681 ms
node planner-check.mjs | 0 | 7386 ms
ruff check backend tests | 0 | 74 ms
ruff format --check backend tests | 0 | 69 ms
python -m tests.evaluate_reading | 0 | 7422 ms
npm run lint | 0 | 4506 ms
node reading-check.mjs | 1 | 81866 ms
npm run lint | 0 | 4632 ms
node reading-check.mjs | 0 | 27054 ms
npm run lint | 0 | 4328 ms
node reading-check.mjs | 0 | 26875 ms
```

## Individual results

Join each ID to the verbatim criterion above. Bare test function names refer to tests/test_reading.py. Browser evidence includes the app and database. Limitations apply to the corresponding sample or verification method.

| ID | Status | Evidence | Test or inspection | Reference | Limit |
|---|---|---|---|---|---|
| S7-01 | PASS | Four matching hashes | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-02 | PASS | Immutable 0–20 | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-03 | PASS | M01–M20 | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-04 | PASS | 78 functional plus 40 nonfunctional | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-05 | PASS | Six FR rows below | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-06 | PASS | Original suite green | full pytest and command log | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Local regression |
| S7-07 | PASS | Five prior Edge scripts green | full pytest and command log | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Local regression |
| S7-08 | PASS | 134 file inventory | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-09 | PASS | Prior migration hashes unchanged and ledgers untouched | test_database.py and Alembic | [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) | Disposable rollback only |
| S7-10 | PASS | Pins unchanged, pip and npm checks clean | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-11 | PASS | Two attached formats selectable | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-12 | PASS | PNG and EPUB text returned | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-13 | PASS | Other owner 404 and revoked session 401 | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-14 | PASS | Five PNGs decoded by signature | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-15 | PASS | Next and Previous | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-16 | PASS | Page three jump in Edge and invalid unit rejected by API | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-17 | PASS | Zoom in, out and fit | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-18 | PASS | Three page mixed file | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-19 | PASS | Rotated scan plus native text | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-20 | PASS | Broken and encrypted rejected | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-21 | PASS | Water flows east and Tamil passage | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-22 | PASS | a before b despite manifest order | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-23 | PASS | Second chapter passage restored | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-24 | PASS | Spine ordinal displayed | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-25 | PASS | Script excluded and only escaped text rendered | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-26 | PASS | PDF page three on refresh | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-27 | PASS | Chapter two passage after resize | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-28 | PASS | Both restored after login | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-29 | PASS | Bad stamp rejected and concurrent moves 200/409 | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-30 | PASS | Zero claims after jumping | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-31 | PASS | Physical 1–2 saved | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-32 | PASS | Manual book with no uploads | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-33 | PASS | Inclusive 1–10 and overlap | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-34 | PASS | Self-reported physical label | test_pace and UI inspection | [READING_PACE_OBSERVATION.md](READING_PACE_OBSERVATION.md) | No attention inference |
| S7-35 | PASS | Invalid bounds refused | test_invalid and test_events | [PHYSICAL_READING_TRACKER.md](PHYSICAL_READING_TRACKER.md) | Declared data |
| S7-36 | PASS | Unknown total yields null | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-37 | PASS | Strict confirmation and shape | test_invalid and test_events | [PHYSICAL_READING_TRACKER.md](PHYSICAL_READING_TRACKER.md) | Declared data |
| S7-38 | PASS | Retry replay flag | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-39 | PASS | Concurrent responses false and true | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-40 | PASS | Undo leaves nine unique | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-41 | PASS | File 2 mapped to print 1 | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-42 | PASS | Changed edition 409 | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-43 | PASS | File 2 mapped to printed 20 | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-44 | PASS | EPUB mapping rejected | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-45 | PASS | Second edition isolated | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-46 | PASS | Overlap gives 15 unique | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-47 | PASS | Repeated range counted once | test_intervals | [READING_PROGRESS_DOMAIN_MODEL.md](READING_PROGRESS_DOMAIN_MODEL.md) | Integer units |
| S7-48 | PASS | Gaps and unread set preserved | test_intervals | [READING_PROGRESS_DOMAIN_MODEL.md](READING_PROGRESS_DOMAIN_MODEL.md) | Integer units |
| S7-49 | PASS | Percentage tolerance below 0.01 point | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-50 | PASS | Excerpt 100%, physical 0 | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-51 | PASS | Accepted digital sample | test_pace and UI inspection | [READING_PACE_OBSERVATION.md](READING_PACE_OBSERVATION.md) | No attention inference |
| S7-52 | PASS | Distinct provenance | test_pace and UI inspection | [READING_PACE_OBSERVATION.md](READING_PACE_OBSERVATION.md) | No attention inference |
| S7-53 | PASS | Ten in twenty gives 30 per hour | test_pace and UI inspection | [READING_PACE_OBSERVATION.md](READING_PACE_OBSERVATION.md) | No attention inference |
| S7-54 | PASS | Thirty seconds insufficient | test_pace and UI inspection | [READING_PACE_OBSERVATION.md](READING_PACE_OBSERVATION.md) | No attention inference |
| S7-55 | PASS | Foreground estimate labelled in UI | test_pace and UI inspection | [READING_PACE_OBSERVATION.md](READING_PACE_OBSERVATION.md) | No attention inference |
| S7-56 | PASS | Five of ten remain | test_replan and test_events | [READER_PLANNER_INTEGRATION.md](READER_PLANNER_INTEGRATION.md) | Contiguous offsets only |
| S7-57 | PASS | Other one-unit job retained | test_replan and test_events | [READER_PLANNER_INTEGRATION.md](READER_PLANNER_INTEGRATION.md) | Contiguous offsets only |
| S7-58 | PASS | 4–5 alone blocks automatic offset | test_replan and test_events | [READER_PLANNER_INTEGRATION.md](READER_PLANNER_INTEGRATION.md) | Contiguous offsets only |
| S7-59 | PASS | Explicit preview and confirm | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-60 | PASS | Infeasible result leaves original version | test_replan and test_events | [READER_PLANNER_INTEGRATION.md](READER_PLANNER_INTEGRATION.md) | Contiguous offsets only |
| S7-61 | PASS | Independent editions | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-62 | PASS | Second authenticated Edge context | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-63 | PASS | Two new tables | test_database.py and Alembic | [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) | Disposable rollback only |
| S7-64 | PASS | Disposable migration cycle | test_database.py and Alembic | [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) | Disposable rollback only |
| S7-65 | PASS | Seeded plan and prior records survive | test_database.py and Alembic | [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) | Disposable rollback only |
| S7-66 | PASS | Invalid foreign key and mutation grants checked | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-67 | PASS | Failed inserts rolled back | test_events | [READING_PROGRESS_SYNCHRONIZATION.md](READING_PROGRESS_SYNCHRONIZATION.md) | Self-report |
| S7-68 | PASS | Second account denied | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-69 | PASS | Foreign revision 404 and event summary denied | test_replan and test_events | [READER_PLANNER_INTEGRATION.md](READER_PLANNER_INTEGRATION.md) | Contiguous offsets only |
| S7-70 | PASS | No-store and private file scan | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-71 | PASS | Versioned location and event contracts | test_reader, test_reader_session, test_bad_storage | [READING_DATA_SECURITY.md](READING_DATA_SECURITY.md) | Supported formats only |
| S7-72 | PASS | Real PNG natural width checked | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-73 | PASS | Actual chapter text displayed | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-74 | PASS | Four minute entry | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-75 | PASS | Two of three, one remaining | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-76 | PASS | Optional printed reference and section distinction | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-77 | PASS | Withdrawal then new plan | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-78 | PASS | 390 and 1280 px widths | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-79 | PASS | Committed request aborted then replayed | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-80 | PASS | Full Edge flow | frontend/reading-check.mjs | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Edge viewports |
| S7-81 | PASS | Locally generated sources | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-82 | PASS | Six-unit independent set oracle | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-83 | PASS | 9261 triples and browser overlap | tests/evaluate_reading.py | [DIGITAL_READER_ARCHITECTURE.md](DIGITAL_READER_ARCHITECTURE.md) | Synthetic samples |
| S7-84 | PASS | Limited estimates and local timings | test_pace and UI inspection | [READING_PACE_OBSERVATION.md](READING_PACE_OBSERVATION.md) | No attention inference |
| S7-85 | PASS | Final commands successful | full pytest and command log | [READING_TRACKER_EVALUATION.md](READING_TRACKER_EVALUATION.md) | Local regression |
| S7-86 | PASS | Ten documentation files inventoried | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-87 | PASS | Official stage and module rows below | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-88 | PASS | No live calls | ledger queries and budget regressions | [STAGE_07_API_BUDGET.md](STAGE_07_API_BUDGET.md) | Balance unverified |
| S7-89 | PASS | Explicit claims only and scoped file inventory | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |
| S7-90 | PASS | No Stage 8 work | manifest comparison and scope review | [STAGE_07_BASELINE.json](STAGE_07_BASELINE.json) | Local inventory |

## File reconciliation

Added backend/reading/{__init__,api,domain,schema}.py, backend/alembic/versions/0006_reading.py, frontend/app/library/reading.tsx, frontend/reading-check.mjs, tests/evaluate_reading.py and tests/test_reading.py for the reader, event service, persistence and verification. Updated backend/main.py, backend/models.py, backend/ingestion/extract.py, backend/planner/api.py, frontend/app/library/page.tsx, frontend/app/library/planner.tsx and tests/test_database.py for routing, metadata, rendering, preview integrity, UI reuse and migration coverage.

The ten new Markdown documents are this validation and the nine reading, evaluation, security and budget guides referenced above. Additional evidence is STAGE_07_BASELINE.json. Updated README.md and docs/SYSTEM_ARCHITECTURE.md, docs/DATABASE_SCHEMA.md, docs/API_CONTRACTS.md, docs/DEPENDENCY_REGISTER.md and docs/ADAPTIVE_REPLANNING.md. No environment or dependency changes.
