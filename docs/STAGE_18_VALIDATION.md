# Stage 18 validation

## Frozen scope, mapping and test plan

| 18 | Autonomous Orchestration and API Gateway | Exercise gateway denials, budget reservations, timeouts and idempotent recovery. |

Gateway policy and ledger concurrency tests

| FR-M20-001 | MUST | 18 | Workflow routing. Controlled AI-agent coordination. Deterministic decision enforcement. API gateway. | A proposed action goes through the gateway and cannot override Python. |

| FR-M20-002 | MUST | 18 | Usage ledger. Credit-budget protection. | A reservation prevents a competing request from exceeding the cap. |

| FR-M20-003 | MUST | 18 | Retry and timeout management. API health monitoring. Error handling. Safe workflow recovery. | Simulate an outage and verify bounded attempts and single recovery. |

| FR-M20-004 | MUST | 18 | Access-control validation. Source-grounding validation. Reading-position validation. Audit records. | Deny wrong-owner, unsupported and future-context actions and inspect redacted audit reasons. |

## Implementation and acceptance evidence

FR-M20-001 and 004 pass test_workflows with authenticated intent, supported action selection, unknown action rejection, stale evidence denial, foreign owner 404 and redacted receipt. FR-M20-002 passes test_limits with one of two competing requests reserved under a test ceiling. FR-M20-003 passes five mocked HTTP cases plus a double local timeout, rate threshold, concurrent duplicate and altered key checks. python -m pytest tests/test_gateway.py tests/test_insights.py passed 24 tests. Edge dropped the committed graph response and the same request returned a replay receipt. Graph first node appeared in 277 ms in one run. See STAGE_18_ARCHITECTURE.md and STAGE_18_WORKFLOWS.md for policy, integration and limitations. No persistent background agent or live provider probe.

## Verification

- Targeted tests plus python -m pytest -q --tb=short --deselect=tests/test_database.py::test_migration_cycle passed 238 tests. One prohibited migration rollback test excluded throughout by owner instruction.
- Ruff check and format --check backend tests, pip check, npm run lint, typecheck, build and npm ls --all passed.
- Edge with local test server, isolated worker, production Next and cached speech replay passed workflow, graph, voice and insight checks.
- Alembic current and check on dev, test and migration_test passed. Frozen SHA-256 checks and tests/check_private.py passed.
- No billable calls, attempts, retries, usage or reservations for this stage. No new balance check. See STAGES_15_19_LIMITATIONS.md for L1–L7, all retained.

## Changes from pre-edit manifest

diff ['backend/catalog/providers.py', 'backend/ingestion/akshar.py', 'backend/insights/provider.py', 'backend/main.py', 'backend/models.py', 'backend/speech.py', 'frontend/app/library/quiz.tsx', 'tests/test_database.py']
new ['backend/alembic/versions/0012_gateway.py', 'backend/gateway.py', 'backend/gateway_schema.py', 'backend/transport.py', 'docs/STAGE_18_BASELINE.json', 'frontend/workflow-check.mjs', 'tests/test_gateway.py']

Plus this report and docs/STAGE_18_ARCHITECTURE.md, docs/STAGE_18_WORKFLOWS.md.

## Verdict

PASS within the evidence above. Stage 20 remains locked.
