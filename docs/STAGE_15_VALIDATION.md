# Stage 15 validation

## Frozen scope, mapping and test plan

| 15 | Intelligent Resume and Book Recovery | Demonstrate voluntary restart and suppression after pause or discontinuation. |

Recovery service and reader controls, inactivity and suppression tests

| FR-M15-001 | MUST | 15 | Detect reading inactivity using reliable initial rules. Provide non-punitive encouragement. Generate progress-specific recaps. | A qualifying gap offers a neutral restart at the saved position. |

| FR-M15-002 | COULD | 15 | Conduct optional recall checks. | Declining the check leaves recall unchanged. |

| FR-M15-003 | MUST | 15 | Identify forgotten concepts. Generate audio recaps. Recalculate remaining reading schedules. | A missed concept informs an authorized audio recap and remaining schedule. |

| FR-M15-004 | MUST | 15 | Respect voluntary pause or abandonment decisions. | Suppress recovery for paused or discontinued journeys. |

## Implementation and acceptance evidence

GET /api/v1/reading/{book}/recovery is an authenticated, read-only projection. Last book-specific plan membership determines suppression even after omission from later plans. A seven UTC calendar day threshold uses the latest effective reported day. Fully covered editions or documents suppress offers. User-entered dates can be inaccurate. No new database state.

FR-M15-001 and 004 pass test_gap and test_recovery, including 1, 6, 7 and 90 days, multiple books, wrong owner 404, invalid page, no history, empty print source, completion, pause and discontinuation. FR-M15-002 uses the existing optional checkpoint after resume. Dismissal is local and does not submit an answer. FR-M15-003 uses supported gaps and estimated recall for ranking, not a diagnosis of forgetting. Edge completed local speech after a wrong answer, resumed and dismissed. Existing reader revision recalculates remaining work and requires confirmation. Review is separate from scheduled page counts. See STAGE_15_EVALUATION.md. Initial missing route imports were corrected before the full run.

## Verification

- Targeted tests plus python -m pytest -q --tb=short --deselect=tests/test_database.py::test_migration_cycle passed 228 tests. One prohibited migration rollback test excluded throughout by owner instruction.
- Ruff check and format --check backend tests, pip check, npm run lint, typecheck, build and npm ls --all passed.
- Edge with local test server, isolated worker, production Next and cached speech replay passed recovery-check.mjs, planner-check.mjs and reading-check.mjs.
- Alembic current and check on dev, test and migration_test passed. Frozen SHA-256 checks and tests/check_private.py passed.
- No billable calls, attempts, retries, usage or reservations for this stage. No new balance check. See STAGES_15_19_LIMITATIONS.md for L1–L7, all retained.

## Changes from pre-edit manifest

diff ['backend/main.py', 'frontend/app/library/reading.tsx']
new ['backend/recovery.py', 'docs/STAGES_15_19_AUDIT.md', 'docs/STAGES_15_19_LIMITATIONS.md', 'docs/STAGES_15_19_TRACEABILITY.md', 'docs/STAGE_15_BASELINE.json', 'frontend/app/library/recovery.tsx', 'frontend/recovery-check.mjs', 'tests/test_recovery.py']

Plus this report and docs/STAGE_15_EVALUATION.md.

## Verdict

PASS within the evidence above. Stage 20 remains locked.
