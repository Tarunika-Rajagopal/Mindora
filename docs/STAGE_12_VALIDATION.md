# Stage 12

## 12.8 Stage 12 acceptance gates

| ID     | Criterion                                                 |
| ------ | --------------------------------------------------------- |
| S12-01 | Prior baseline preserved                                  |
| S12-02 | Official comprehension and spoiler requirements mapped    |
| S12-03 | Reading coverage distinguished from comprehension         |
| S12-04 | Assessment evidence model operational                     |
| S12-05 | Deterministic comprehension metrics verified              |
| S12-06 | Evidence uncertainty preserved                            |
| S12-07 | Knowledge-gap detection operational                       |
| S12-08 | Unassessed concepts distinguished from weak concepts      |
| S12-09 | Grounded review recommendations verified                  |
| S12-10 | Deterministic reading-boundary policy operational         |
| S12-11 | Unread chunks excluded before generation                  |
| S12-12 | Non-contiguous coverage handled safely                    |
| S12-13 | Genre override changes spoiler policy correctly           |
| S12-14 | Answer-output validation operational                      |
| S12-15 | Cached response boundary safety verified                  |
| S12-16 | Adversarial spoiler and injection tests executed          |
| S12-17 | Comprehension and gap frontend operational                |
| S12-18 | Independent evaluation and limitations documented         |
| S12-19 | Regression, privacy, budget and documentation checks pass |
| S12-20 | Stage 13 remains locked                                   |

## A–C | Decision, authorization and requirements

PASS for the scoped requirements below. Owner authorized conditional advancement after the preceding stage passed. The file manifest STAGE_12_BASELINE.json and unchanged frozen specification hashes document the boundary. Existing migrations preserved.

| Requirement | Priority | Stage | Frozen scope | Check |
|---|---|---|---|---|
| FR-M12-001 | MUST | 12 | Identify missing concepts. Detect possible misconceptions. Identify prerequisite weaknesses. | Tie each suspected gap to a response and distinguish missing prerequisites. |
| FR-M12-002 | MUST | 12 | Retrieve relevant evidence. Provide personalized corrective explanations. Reassess previously misunderstood concepts. | Retrieve a supporting passage, explain and retest the concept. |
| FR-M12-003 | MUST | 12 | Track independent explanation ability. Distinguish recognition from actual understanding. | Record separate evidence for recognition and unaided explanation. |
| FR-M13-001 | MUST | 12 | Character extraction. Character relationship mapping. Story timeline tracking. Previously revealed event tracking. | Check characters, links and event order against revealed scenes. |
| FR-M13-002 | MUST | 12 | Progress-bounded summaries. Spoiler-safe questions. Spoiler-aware retrieval and output validation. | Verify no later fact in recap, question, retrieved evidence or final answer. |

## D–L | Implementation, interface and evidence

Existing attempts and bounded Stage 9 sources drive /learning. No schema change. Fiction prefix filtering applies to retrieval, quizzes and revealed scene timelines. Edge exercised a miss followed by a successful targeted variant and an inconsistent result. See the seven-case evaluation. No external AI processing. No general story interpretation or psychological claims.

## M–P | Regression, quality and files

Backend regression via python -m pytest -q --tb=short passed 216 with zero failures or skips (209 preceding and 7 new). Ruff check and format --check backend tests, python -m pip check, npm run lint, npm run typecheck, npm run build and npm ls --all passed. Alembic current and check on dev, test and migration_test and disposable migration cycles verified. Private file scan and frozen hash comparison passed.

Added backend/learning.py, frontend/learning-check.mjs and tests/test_learning.py. Updated backend/main.py, backend/tutor.py, backend/quiz.py and frontend/app/library/quiz.tsx.

New or completed documents in docs include STAGE_12_BASELINE.json and COMPREHENSION_ENGINE.md, KNOWLEDGE_GAP_DETECTION.md, SPOILER_SAFETY_ARCHITECTURE.md, READING_BOUNDARY_POLICY.md, COMPREHENSION_EVIDENCE_MODEL.md, STAGE_12_EVALUATION.md, STAGE_12_API_BUDGET.md, STAGE_12_VALIDATION.md.

## Q | Evidence keyed to the verbatim checklist

| Gate | Status | Test or inspection and result | Document | Scope limit |
|---|---|---|---|---|
| S12-01 | PASS | Stage 11 snapshot and regression | [STAGE_12_VALIDATION.md](STAGE_12_VALIDATION.md) | Local machine |
| S12-02 | PASS | M12 and M13 frozen mapping | [COMPREHENSION_EVIDENCE_MODEL.md](COMPREHENSION_EVIDENCE_MODEL.md) | English extraction |
| S12-03 | PASS | test_story all read initially unassessed | [COMPREHENSION_ENGINE.md](COMPREHENSION_ENGINE.md) | No inference from time |
| S12-04 | PASS | test_summary and quiz history | [COMPREHENSION_EVIDENCE_MODEL.md](COMPREHENSION_EVIDENCE_MODEL.md) | Existing attempts only |
| S12-05 | PASS | test_summary 0.5 mixed outcomes | [COMPREHENSION_ENGINE.md](COMPREHENSION_ENGINE.md) | Latest three |
| S12-06 | PASS | test_summary null cold start | [COMPREHENSION_ENGINE.md](COMPREHENSION_ENGINE.md) | No calibration |
| S12-07 | PASS | test_summary two misses | [KNOWLEDGE_GAP_DETECTION.md](KNOWLEDGE_GAP_DETECTION.md) | No diagnosis |
| S12-08 | PASS | test_story new labels | [KNOWLEDGE_GAP_DETECTION.md](KNOWLEDGE_GAP_DETECTION.md) | Lexical concepts |
| S12-09 | PASS | learning-check.mjs correction and retest | [KNOWLEDGE_GAP_DETECTION.md](KNOWLEDGE_GAP_DETECTION.md) | One per variant |
| S12-10 | PASS | test_story position 7 with gap | [READING_BOUNDARY_POLICY.md](READING_BOUNDARY_POLICY.md) | Confirmed prefix |
| S12-11 | PASS | test_story absent future name | [SPOILER_SAFETY_ARCHITECTURE.md](SPOILER_SAFETY_ARCHITECTURE.md) | Synthetic fiction |
| S12-12 | PASS | test_story fills 6 | [READING_BOUNDARY_POLICY.md](READING_BOUNDARY_POLICY.md) | No chapter inference |
| S12-13 | PASS | test_story Technical switch | [SPOILER_SAFETY_ARCHITECTURE.md](SPOILER_SAFETY_ARCHITECTURE.md) | Override dependent |
| S12-14 | PASS | test_adapter forged sentence rejected | [SPOILER_SAFETY_ARCHITECTURE.md](SPOILER_SAFETY_ARCHITECTURE.md) | Exact sentence guard |
| S12-15 | PASS | test_tutor withdrawal and deletion | [READING_BOUNDARY_POLICY.md](READING_BOUNDARY_POLICY.md) | Refresh other tabs |
| S12-16 | PASS | test_story three adverse requests | [STAGE_12_EVALUATION.md](STAGE_12_EVALUATION.md) | Finite patterns |
| S12-17 | PASS | Edge possible gap then inconsistent | [COMPREHENSION_ENGINE.md](COMPREHENSION_ENGINE.md) | One browser |
| S12-18 | PASS | Six labelled metrics plus story | [STAGE_12_EVALUATION.md](STAGE_12_EVALUATION.md) | Small fixture |
| S12-19 | PASS | Regression and no paid usage | [STAGE_12_API_BUDGET.md](STAGE_12_API_BUDGET.md) | Local only |
| S12-20 | PASS | File diff before release | [STAGE_12_VALIDATION.md](STAGE_12_VALIDATION.md) | Sequential approval |

## R–T | Frozen acceptance, limitations and control

Demonstrate evidence-based remediation and screen both retrieval and output for future events. PASS within the evidence and limits above. No authorization carries over for paid API usage. Stage 13 stayed locked through certification. Release under the owner’s conditional instruction after PASS.
