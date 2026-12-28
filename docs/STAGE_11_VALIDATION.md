# Stage 11

## 11.9 Stage 11 acceptance gates

| ID     | Criterion                                                  |
| ------ | ---------------------------------------------------------- |
| S11-01 | Prior baseline preserved                                   |
| S11-02 | Official quiz requirements mapped                          |
| S11-03 | Confirmed-reading quiz eligibility verified                |
| S11-04 | Authorized reading-interval triggers operational           |
| S11-05 | Genre-aware question policies operational                  |
| S11-06 | Approved question types implemented                        |
| S11-07 | Questions retain source provenance                         |
| S11-08 | Candidate question validation operational                  |
| S11-09 | Incorrect or unsupported answer keys rejected              |
| S11-10 | Deterministic objective scoring verified                   |
| S11-11 | Subjective scoring limitations preserved                   |
| S11-12 | Adaptive difficulty verified                               |
| S11-13 | Attempts and results persist correctly                     |
| S11-14 | Duplicate-trigger and duplicate-question handling verified |
| S11-15 | Unread-source boundaries enforced                          |
| S11-16 | Cross-user assessment isolation verified                   |
| S11-17 | Actual quiz frontend and browser workflow verified         |
| S11-18 | Independent evaluation documented                          |
| S11-19 | Regression, budget and documentation checks pass           |
| S11-20 | Stage 12 remains locked                                    |

## A–C | Decision, authorization and requirements

PASS for the scoped requirements below. Owner authorized conditional advancement after the preceding stage passed. The file manifest STAGE_11_BASELINE.json and unchanged frozen specification hashes document the boundary. Existing migrations preserved.

| Requirement | Priority | Stage | Frozen scope | Check |
|---|---|---|---|---|
| FR-M08-003 | MUST | 10,11 | Voice-based assessment responses. | Attach a confirmed oral response to the intended question. |
| FR-M11-001 | MUST | 11 | Default checkpoint after every five completed pages. Configurable page, chapter or session checkpoints. | Offer after five completed pages or the configured unit without blocking reading. |
| FR-M11-002 | MUST | 11 | Multiple-choice questions. Short-answer questions. Descriptive questions. | Present each written format with an evidence reference. |
| FR-M11-003 | COULD | 11 | Optional oral answers. | A declined oral option leaves written input available. |
| FR-M11-004 | MUST | 11 | Genre-appropriate questions. Corrective explanations. Assessment history. Adaptive question selection. | A prior mistake influences the next eligible question and appears with correction in history. |

## D–L | Implementation, interface and evidence

Deterministic quiz opportunities from eligible passages with confirmed event and session counts. The UI retains typed fallback, can attach reviewed voice transcripts and displays objective correction or an explicit descriptive rubric. Nine new backend cases plus quiz-check.mjs. See the evaluation for independently reviewed examples. Stage 11 uses zero additional paid calls. Browser regression uses recorded speech responses. Migration 0008_quiz installed with no schema drift.

## M–P | Regression, quality and files

Backend regression via python -m pytest -q --tb=short passed 209 with zero failures or skips (200 preceding and 9 new). Ruff check and format --check backend tests, python -m pip check, npm run lint, npm run typecheck, npm run build and npm ls --all passed. Alembic current and check on dev, test and migration_test and disposable migration cycles verified. Private file scan and frozen hash comparison passed.

Added backend/quiz.py, backend/quiz_schema.py, backend/alembic/versions/0008_quiz.py, frontend/app/library/quiz.tsx, frontend/quiz-check.mjs and tests/test_quiz.py. Modified backend/main.py, backend/models.py, frontend/app/library/reading.tsx and tests/test_database.py.

New or completed documents in docs include STAGE_11_BASELINE.json and ADAPTIVE_QUIZ_ARCHITECTURE.md, QUESTION_GENERATION_POLICY.md, QUIZ_SCORING_ENGINE.md, DIFFICULTY_ADAPTATION.md, ASSESSMENT_EVIDENCE_POLICY.md, STAGE_11_EVALUATION.md, STAGE_11_API_BUDGET.md, STAGE_11_VALIDATION.md.

## Q | Evidence keyed to the verbatim checklist

| Gate | Status | Test or inspection and result | Document | Scope limit |
|---|---|---|---|---|
| S11-01 | PASS | Manifest, immutable hashes, regression | [STAGE_11_VALIDATION.md](STAGE_11_VALIDATION.md) | Local environment |
| S11-02 | PASS | Frozen M08 and M11 mapping | [ADAPTIVE_QUIZ_ARCHITECTURE.md](ADAPTIVE_QUIZ_ARCHITECTURE.md) | Oral optional |
| S11-03 | PASS | test_quiz five units and withdrawal | [ASSESSMENT_EVIDENCE_POLICY.md](ASSESSMENT_EVIDENCE_POLICY.md) | Digital text only |
| S11-04 | PASS | test_quiz threshold, mode and position | [ADAPTIVE_QUIZ_ARCHITECTURE.md](ADAPTIVE_QUIZ_ARCHITECTURE.md) | Settings per view |
| S11-05 | PASS | Stage 5 override and Fiction candidate test | [QUESTION_GENERATION_POLICY.md](QUESTION_GENERATION_POLICY.md) | Explicit override |
| S11-06 | PASS | quiz-check.mjs exercises three formats | [QUESTION_GENERATION_POLICY.md](QUESTION_GENERATION_POLICY.md) | English word spans |
| S11-07 | PASS | test_candidate exact line and ref | [ASSESSMENT_EVIDENCE_POLICY.md](ASSESSMENT_EVIDENCE_POLICY.md) | Original extraction |
| S11-08 | PASS | test_candidate mutated options rejected | [QUESTION_GENERATION_POLICY.md](QUESTION_GENERATION_POLICY.md) | Template checks |
| S11-09 | PASS | test_candidate forged west rejected | [QUESTION_GENERATION_POLICY.md](QUESTION_GENERATION_POLICY.md) | No model proposals |
| S11-10 | PASS | test_candidate four exact scoring checks | [QUIZ_SCORING_ENGINE.md](QUIZ_SCORING_ENGINE.md) | Exact words only |
| S11-11 | PASS | Edge ungraded description | [QUIZ_SCORING_ENGINE.md](QUIZ_SCORING_ENGINE.md) | Requires review |
| S11-12 | PASS | test_level five sequences | [DIFFICULTY_ADAPTATION.md](DIFFICULTY_ADAPTATION.md) | Heuristic |
| S11-13 | PASS | Edge reload and test_quiz voice ID | [ASSESSMENT_EVIDENCE_POLICY.md](ASSESSMENT_EVIDENCE_POLICY.md) | Source lifetime |
| S11-14 | PASS | test_quiz same answer replayed once | [ADAPTIVE_QUIZ_ARCHITECTURE.md](ADAPTIVE_QUIZ_ARCHITECTURE.md) | Per format |
| S11-15 | PASS | test_quiz later name absent | [ASSESSMENT_EVIDENCE_POLICY.md](ASSESSMENT_EVIDENCE_POLICY.md) | Confirmed scope |
| S11-16 | PASS | test_quiz other user 404 | [ASSESSMENT_EVIDENCE_POLICY.md](ASSESSMENT_EVIDENCE_POLICY.md) | Principal filtering |
| S11-17 | PASS | quiz-check.mjs Edge on narrow screen | [STAGE_11_EVALUATION.md](STAGE_11_EVALUATION.md) | One engine |
| S11-18 | PASS | Reviewed geography and synthetic scenes | [STAGE_11_EVALUATION.md](STAGE_11_EVALUATION.md) | Small sample |
| S11-19 | PASS | Full regression and ledger policy | [STAGE_11_API_BUDGET.md](STAGE_11_API_BUDGET.md) | No live tests |
| S11-20 | PASS | Stage files and diff inspected | [STAGE_11_VALIDATION.md](STAGE_11_VALIDATION.md) | Conditional release |

## R–T | Frozen acceptance, limitations and control

Validate checkpoint configuration, answer keys, skip behavior and assessment history. PASS within the evidence and limits above. No authorization carries over for paid API usage. Stage 12 stayed locked through certification. Release under the owner’s conditional instruction after PASS.
