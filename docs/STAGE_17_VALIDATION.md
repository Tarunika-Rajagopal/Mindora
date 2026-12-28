# Stage 17 validation

## Frozen scope, mapping and test plan

| 17 | Final Reading Intelligence Dashboard | Reconcile dashboard and exports to owner records including empty histories. |

Owner dashboard and export reconciliation

| FR-M19-001 | MUST | 17 | Personal reading library. Multiple active book journeys. Per-book progress bars. Planned and completed sessions. Reading time. | Compare two books, their session counts and time with saved records. |

| FR-M19-002 | MUST | 17 | Assessment history. Revision status. Knowledge graph access. Learning reports. | Open the corresponding assessment, revision, graph and learning records. |

| FR-M19-003 | MUST | 17 | Personalized encouragement. Data exports. | Check that encouragement and export match the owner’s history. |

## Implementation and acceptance evidence

M19. POST /api/v1/dashboard accepts up to 50 book UUIDs. Owner lock, deduplication and library checks precede aggregation. No new schema. Export downloads the same timestamped JSON snapshot shown for the current library page. It is a reading report, not an account archive. Refresh after edits. Active timer seconds are separate from claim time. Planned sessions are slots from the latest saved plan. Physical and digital units remain separate. Historical scores omit private text. Live learning and review details use current source boundaries.

FR-M19-001–003. python -m pytest tests/test_dashboard.py passed both cases. A two-book fixture showed 300 seconds and one ended session on the print book, five digital units and zero ended sessions on the other. Empty selection returned no rows, foreign selection 404. 4,000 synthetic claims produced 7,998,000 seconds across 30 days. Browser verified retry after network failure, JSON parity for wrong answer and five units, gap visibility, mobile width at 390 and desktop refresh at 1280. Per-book reader provides access to graph, assessment and notebook. Large-history check is arithmetic only. Per-document projections may be expensive. Graph first node 267 ms on this single regression run.

## Verification

- Targeted tests plus python -m pytest -q --tb=short --deselect=tests/test_database.py::test_migration_cycle passed 232 tests. One prohibited migration rollback test excluded throughout by owner instruction.
- Ruff check and format --check backend tests, pip check, npm run lint, typecheck, build and npm ls --all passed.
- Edge with local test server, isolated worker, production Next and cached speech replay passed dashboard, library, graph and practice checks.
- Alembic current and check on dev, test and migration_test passed. Frozen SHA-256 checks and tests/check_private.py passed.
- No billable calls, attempts, retries, usage or reservations for this stage. No new balance check. See STAGES_15_19_LIMITATIONS.md for L1–L7, all retained.

## Changes from pre-edit manifest

diff ['backend/main.py', 'frontend/app/library/page.tsx']
new ['backend/dashboard.py', 'docs/STAGE_17_BASELINE.json', 'frontend/app/library/dashboard.tsx', 'frontend/dashboard-check.mjs', 'tests/test_dashboard.py']

Plus this report and .

## Verdict

PASS within the evidence above. Stage 20 remains locked.
