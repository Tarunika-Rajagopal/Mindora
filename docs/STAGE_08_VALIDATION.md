# Stage 8

## 8.8 Stage 8 acceptance gates

| ID    | Criterion                                               |
| ----- | ------------------------------------------------------- |
| S8-01 | Frozen baseline and previous tests preserved            |
| S8-02 | Official Stage 8 requirements mapped                    |
| S8-03 | Authenticated notes lifecycle operational               |
| S8-04 | Source-grounded highlight anchors operational           |
| S8-05 | Unreliable source anchors handled honestly              |
| S8-06 | Physical annotations work without files                 |
| S8-07 | User-authored and source-derived evidence distinguished |
| S8-08 | Session start, pause, resume and end operational        |
| S8-09 | Session active-time calculations validated              |
| S8-10 | Duplicate and overlapping duration accounting prevented |
| S8-11 | Interrupted sessions recover safely                     |
| S8-12 | Stage 7 progress integration verified                   |
| S8-13 | Multiple-book isolation verified                        |
| S8-14 | Database migrations and privileges verified             |
| S8-15 | Cross-user annotation and session access denied         |
| S8-16 | Actual browser workflows verified                       |
| S8-17 | Document-size and text-selection limitations reconciled |
| S8-18 | Regression and code-quality checks pass                 |
| S8-19 | Mandatory documentation complete and zero paid usage    |
| S8-20 | Stage 9 remains locked                                  |

## A–C | Scope, approval and frozen requirements

Owner approved Stage 7 and sequential progression conditional on each stage passing, with no paid authorization. All four frozen hashes matched §5 before changes. The 169 prior tests passed before work in 64.60 s. The 154-file inventory in STAGE_08_BASELINE.json was assembled retrospectively from pre-edit source snapshots of the five modified files and unchanged on-disk files. Those snapshots normalize whitespace at EOF and line endings. It is not a byte-exact pre-edit manifest. Roadmap, module registry, previous migrations and provider ledgers unchanged.

| ID | Priority | Stage | Requirement | Acceptance |
|---|---|---|---|---|
| FR-M06-003 | MUST | 8 | Bookmarks. Highlights. | Restore saved marks at the selected text. |
| FR-M06-004 | MUST | 7,8 | Reading session tracking. Progress visualization. | A completed session updates visible progress once. |
| FR-M09-001 | MUST | 8 | Text notes. | A typed entry persists. |
| FR-M09-003 | MUST | 8 | Highlights. Bookmarks. Book-specific organization. Concept categorization. | Retrieve marks by book and concept without cross-book leakage. |
| FR-M09-004 | MUST | 8 | Semantic duplicate detection. Searchable annotations. Source references. | Search locates a sourced note and flags a paraphrase without merging. |
| FR-M09-005 | MUST | 8 | Edit, export and deletion controls. | Edit, export and delete an owned entry and verify its absence in subsequent searches. |

## D–H | Implementation and verification

Library → Reading & progress includes the notebook and session history. See NOTES_HIGHLIGHTS_ARCHITECTURE.md for contracts and ANNOTATION_ANCHOR_POLICY.md for the EPUB selection and PDF page distinction. READING_SESSION_MANAGEMENT.md explains owner locks, interruption and Stage 7 claim linkage. 0007_study adds annotations and study_sessions. Alembic upgrade head, current and check with backend/alembic.ini and targets dev, test and migration_test found head and no drift. Isolated downgrade/reapplication and earlier record preservation ran via tests/test_database.py. No normal development rollback. Edge exercised physical and digital sessions, notes, export, deletion, selection restore and planner workflow with real local storage.

## I–N | Evaluation, privacy and regression

See STAGE_08_EVALUATION.md for independent arithmetic and browser results, STAGE_08_SECURITY.md for access controls and STAGE_08_API_BUDGET.md for the local-only ledger. Zero live requests or credits, balance unverified. No new dependencies. python -m pytest -q --tb=short passed 177 in 62.70 s, 169 prior and eight new with no skips. Ruff check and format --check backend tests clean (65 files). python -m pip check, npm run lint, npm run typecheck, npm run build and npm ls --all exited zero.

## O–P | File inventory

Added backend/study.py, backend/study_schema.py, backend/alembic/versions/0007_study.py, tests/test_study.py and frontend/study-check.mjs. Modified backend/main.py, backend/models.py, backend/reading/api.py, tests/test_database.py and frontend/app/library/reading.tsx. Documentation additions in docs are STAGE_08_BASELINE.json, this validation file and NOTES_HIGHLIGHTS_ARCHITECTURE.md, ANNOTATION_ANCHOR_POLICY.md, READING_SESSION_MANAGEMENT.md, STAGE_08_SECURITY.md, STAGE_08_API_BUDGET.md, STAGE_08_EVALUATION.md.

## Q | Gate evidence

Criteria above are verbatim. Test functions refer to tests/test_study.py. Edge refers to frontend/study-check.mjs.

| ID | Verdict | Evidence and test | Document | Limitation |
|---|---|---|---|---|
| S8-01 | PASS | Frozen SHA checks, full pytest | [STAGE_08_EVALUATION](STAGE_08_EVALUATION.md) | Normalized source inventory |
| S8-02 | PASS | Six frozen rows above, trace review | [NOTES_HIGHLIGHTS_ARCHITECTURE](NOTES_HIGHLIGHTS_ARCHITECTURE.md) | Voice notes later |
| S8-03 | PASS | Edge edit, export, delete and surviving similar entry | [NOTES_HIGHLIGHTS_ARCHITECTURE](NOTES_HIGHLIGHTS_ARCHITECTURE.md) | 500 per book |
| S8-04 | PASS | test_anchor and Edge restored Water | [ANNOTATION_ANCHOR_POLICY](ANNOTATION_ANCHOR_POLICY.md) | Single block |
| S8-05 | PASS | test_anchor rejects forged text and stale identity | [ANNOTATION_ANCHOR_POLICY](ANNOTATION_ANCHOR_POLICY.md) | No remapping |
| S8-06 | PASS | test_study no attachment needed | [NOTES_HIGHLIGHTS_ARCHITECTURE](NOTES_HIGHLIGHTS_ARCHITECTURE.md) | Self-report |
| S8-07 | PASS | test_anchor and Edge distinguish private body and quote | [ANNOTATION_ANCHOR_POLICY](ANNOTATION_ANCHOR_POLICY.md) | No AI |
| S8-08 | PASS | test_study pause race and terminal states | [READING_SESSION_MANAGEMENT](READING_SESSION_MANAGEMENT.md) | Single active owner |
| S8-09 | PASS | test_duration gives 45 active seconds | [READING_SESSION_MANAGEMENT](READING_SESSION_MANAGEMENT.md) | Whole seconds |
| S8-10 | PASS | test_study replay and other-book denial | [READING_SESSION_MANAGEMENT](READING_SESSION_MANAGEMENT.md) | No combined totals |
| S8-11 | PASS | test_study interruption at lease expiry | [READING_SESSION_MANAGEMENT](READING_SESSION_MANAGEMENT.md) | 90 s grace |
| S8-12 | PASS | test_study and Edge claim, withdrawal and revision | [READING_SESSION_MANAGEMENT](READING_SESSION_MANAGEMENT.md) | Confirmation required |
| S8-13 | PASS | test_study second book empty | [STAGE_08_API_BUDGET](STAGE_08_API_BUDGET.md) | One owner at a time |
| S8-14 | PASS | test_database.py cycle and test_study grants | [STAGE_08_API_BUDGET](STAGE_08_API_BUDGET.md) | Disposable rollback |
| S8-15 | PASS | test_study foreign operations denied | [STAGE_08_API_BUDGET](STAGE_08_API_BUDGET.md) | Application role trusted |
| S8-16 | PASS | Edge at two viewport widths | [STAGE_08_EVALUATION](STAGE_08_EVALUATION.md) | One browser engine |
| S8-17 | PASS | extract.py, epub.py, schema_v1.py and test_anchor | [ANNOTATION_ANCHOR_POLICY](ANNOTATION_ANCHOR_POLICY.md) | 32 units |
| S8-18 | PASS | Full tests and quality checks above | [STAGE_08_EVALUATION](STAGE_08_EVALUATION.md) | Local only |
| S8-19 | PASS | File inventory and zero live calls | [STAGE_08_SECURITY](STAGE_08_SECURITY.md) | Balance unverified |
| S8-20 | PASS | Stage inventory at closure excludes later work | [NOTES_HIGHLIGHTS_ARCHITECTURE](NOTES_HIGHLIGHTS_ARCHITECTURE.md) | Conditional release only |

## R–T | Official verdict, limits and release

PASS for the frozen Stage 8 criterion “Retrieve, edit, export and delete private annotations and reconcile sessions.” M06 selected-text restoration uses EPUB. M09 source references, search, concept filtering, paraphrase suggestion and independent deletion passed. PDF page-only marks and narrow English concept normalization are explicit limits. Stage 9 remained locked through Stage 8 testing. The owner's conditional authorization takes effect after certification.

Final verification passed for all seven Edge workflows (study, auth, library, document, insight, planner, reading). Frozen hashes rechecked and tests/check_private.py found no matches across 167 repository and 108 build files.
