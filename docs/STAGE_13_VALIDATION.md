# Stage 13

## 13.8 Stage 13 acceptance gates

| ID     | Criterion                                              |
| ------ | ------------------------------------------------------ |
| S13-01 | Prior baseline preserved                               |
| S13-02 | Official memory requirements mapped                    |
| S13-03 | Persistent learning-state model implemented            |
| S13-04 | Memory state linked to authorized evidence             |
| S13-05 | Quiz and review evidence integrated                    |
| S13-06 | Approved spaced-repetition implementation verified     |
| S13-07 | Deterministic review scheduling operational            |
| S13-08 | First-exposure and cold-start handling verified        |
| S13-09 | Successful and failed recall updates verified          |
| S13-10 | Duplicate memory events prevented                      |
| S13-11 | Corrections safely update memory state                 |
| S13-12 | Due-review queue operational                           |
| S13-13 | Multiple-book review isolation verified                |
| S13-14 | Memory estimates and uncertainty distinguished         |
| S13-15 | Existing planner integration verified where authorized |
| S13-16 | Actual memory and review frontend operational          |
| S13-17 | Cross-user memory access denied                        |
| S13-18 | Reference scheduler evaluation documented              |
| S13-19 | Regression, security and documentation checks pass     |
| S13-20 | Stage 14 remains locked                                |

## A–C | Decision, authorization and requirements

PASS for the scoped requirements below. Owner authorized conditional advancement after the preceding stage passed. The file manifest STAGE_13_BASELINE.json and unchanged frozen specification hashes document the boundary. Existing migrations preserved.

| Requirement | Priority | Stage | Frozen scope | Check |
|---|---|---|---|---|
| FR-M14-001 | MUST | 13 | Concept-specific recall history. Estimated memory retention. Spaced repetition scheduling. | A dated response affects only its concept and results in a reproducible due date. |
| FR-M14-002 | MUST | 13 | Concept-specific revision priority. Assessment-driven memory updates. Time-budget-aware review. | A limited review window selects prioritized items within available minutes. |
| FR-M14-003 | MUST | 13 | Cold-start handling. Uncertainty handling. | An unseen concept shows uncertainty without a precise estimate. |

## D–L | Implementation, interface and evidence

Installed pinned Py-FSRS and 0009_memory. POST /memory and /memory/rate derive review windows, process explicit ratings and replay after correction. Edge exercised the two-minute queue and restored cold state. See STAGE_13_EVALUATION.md for four initial intervals and five reference events. No external generation or additional paid use.

## M–P | Regression, quality and files

Backend regression via python -m pytest -q --tb=short passed 223 with zero failures or skips (216 preceding and 7 new). Ruff check and format --check backend tests, python -m pip check, npm run lint, npm run typecheck, npm run build and npm ls --all passed. Alembic current and check on dev, test and migration_test and disposable migration cycles verified. Private file scan and frozen hash comparison passed.

Added backend/memory.py, backend/memory_schema.py, backend/alembic/versions/0009_memory.py, frontend/memory-check.mjs and tests/test_memory.py. Updated backend/main.py, backend/models.py, backend/requirements.txt, frontend/app/library/quiz.tsx and tests/test_database.py.

New or completed documents in docs include STAGE_13_BASELINE.json and MEMORY_DIGITAL_TWIN_ARCHITECTURE.md, MEMORY_STATE_MODEL.md, SPACED_REPETITION_ENGINE.md, REVIEW_SCHEDULING_POLICY.md, MEMORY_EVIDENCE_AND_LIMITATIONS.md, STAGE_13_EVALUATION.md, STAGE_13_API_BUDGET.md, STAGE_13_VALIDATION.md.

## Q | Evidence keyed to the verbatim checklist

| Gate | Status | Test or inspection and result | Document | Scope limit |
|---|---|---|---|---|
| S13-01 | PASS | Snapshot and full pytest | [STAGE_13_VALIDATION.md](STAGE_13_VALIDATION.md) | Local test database |
| S13-02 | PASS | M14 frozen mapping | [MEMORY_DIGITAL_TWIN_ARCHITECTURE.md](MEMORY_DIGITAL_TWIN_ARCHITECTURE.md) | Recall only |
| S13-03 | PASS | test_memory persisted replay | [MEMORY_STATE_MODEL.md](MEMORY_STATE_MODEL.md) | Document scope |
| S13-04 | PASS | test_memory owner and source reference | [MEMORY_STATE_MODEL.md](MEMORY_STATE_MODEL.md) | Current anchors |
| S13-05 | PASS | Edge priority after wrong quiz answer | [REVIEW_SCHEDULING_POLICY.md](REVIEW_SCHEDULING_POLICY.md) | Separate ratings |
| S13-06 | PASS | test_reference four intervals | [SPACED_REPETITION_ENGINE.md](SPACED_REPETITION_ENGINE.md) | Pinned version |
| S13-07 | PASS | test_replay five dated events | [SPACED_REPETITION_ENGINE.md](SPACED_REPETITION_ENGINE.md) | No fuzz |
| S13-08 | PASS | test_reference unknown before review | [MEMORY_EVIDENCE_AND_LIMITATIONS.md](MEMORY_EVIDENCE_AND_LIMITATIONS.md) | No estimate |
| S13-09 | PASS | test_replay two failures and later successes | [SPACED_REPETITION_ENGINE.md](SPACED_REPETITION_ENGINE.md) | User-rated |
| S13-10 | PASS | test_memory repeated UUID | [MEMORY_STATE_MODEL.md](MEMORY_STATE_MODEL.md) | Per action ID |
| S13-11 | PASS | test_memory correction restores unknown | [MEMORY_STATE_MODEL.md](MEMORY_STATE_MODEL.md) | Latest first |
| S13-12 | PASS | test_time two minute priority | [REVIEW_SCHEDULING_POLICY.md](REVIEW_SCHEDULING_POLICY.md) | Two minutes per item |
| S13-13 | PASS | test_memory separate second book | [MEMORY_DIGITAL_TWIN_ARCHITECTURE.md](MEMORY_DIGITAL_TWIN_ARCHITECTURE.md) | Per document queue |
| S13-14 | PASS | Edge estimate and unknown | [MEMORY_EVIDENCE_AND_LIMITATIONS.md](MEMORY_EVIDENCE_AND_LIMITATIONS.md) | No calibration |
| S13-15 | PASS | test_time New York capacity | [REVIEW_SCHEDULING_POLICY.md](REVIEW_SCHEDULING_POLICY.md) | Advisory |
| S13-16 | PASS | memory-check.mjs reveal rate undo | [STAGE_13_EVALUATION.md](STAGE_13_EVALUATION.md) | Edge only |
| S13-17 | PASS | test_memory second user denied | [MEMORY_DIGITAL_TWIN_ARCHITECTURE.md](MEMORY_DIGITAL_TWIN_ARCHITECTURE.md) | Application isolation |
| S13-18 | PASS | Independent dates and package comparison | [STAGE_13_EVALUATION.md](STAGE_13_EVALUATION.md) | Synthetic histories |
| S13-19 | PASS | Regression, grants and accounting | [STAGE_13_API_BUDGET.md](STAGE_13_API_BUDGET.md) | No live calls |
| S13-20 | PASS | Scope manifest | [STAGE_13_VALIDATION.md](STAGE_13_VALIDATION.md) | Conditional release |

## R–T | Frozen acceptance, limitations and control

Replay dated recall histories and handle cold starts within available review time. PASS within the evidence and limits above. No authorization carries over for paid API usage. Stage 14 stayed locked through certification. Release under the owner’s conditional instruction after PASS.
