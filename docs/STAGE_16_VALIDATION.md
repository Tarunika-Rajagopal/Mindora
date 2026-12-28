# Stage 16 validation

## Frozen scope, mapping and test plan

| 16 | Knowledge Application and Final Assessment | Demonstrate relevant practice and optional teach-back with separate completion and learning evidence. |

Practice and teach-back, oral and written evidence tests

| FR-M17-001 | MUST | 16 | Practical learning activities. Technical coding exercises when appropriate. Real-life scenarios. | Match an exercise or scenario to the chosen genre and goal. |

| FR-M17-002 | MUST | 16 | Reflection questions. Application-focused assessments. Personal goal connections. Feedback on practical decisions. | Evaluate a practical decision and offer an appropriate reflection. |

| FR-M18-001 | COULD | 16 | Optional genre-appropriate final assessment. | Declining leaves book completion intact. |

| FR-M18-002 | MUST | 16 | Written explanations. Oral explanations. AI follow-up questioning. Concept recall evaluation. Practical understanding evaluation. | Compare written and spoken teach-back with a relevant follow-up and separate recall and use judgments. |

| FR-M18-003 | MUST | 16 | Knowledge gap report. Post-completion revision suggestions. Completion report. | Report supported gaps and suggest review without assuming mastery. |

## Implementation and acceptance evidence

M17 and M18. POST /api/v1/reading/{book}/practice accepts reader scope, goal and final flag. /practice/answer adds UUID, current evidence ref, missing word, confirmed explanation and written or oral method. Existing owner transaction lock and immutable teachbacks (0011_practice) serialize replay. Same UUID and changed submission returns 409. Filter the newest 200 attempts against current facts to exclude withdrawn evidence.

FR-M17-001/002. Programming offers pseudocode and test cases. Daily life and reflection use scenario prompts. Fiction adds a character constraint. Quiz gaps and estimated recall prioritize concepts, attempts rotate coverage and adapt prompts. Subjective English application feedback is heuristic. FR-M18-001–003. A completed document unlocks voluntary final sampling, independent of quiz status. Review gaps, previous sources and targeted revision advice without changing reading progress. The same response rubric applies to written text and confirmed self-transcripts. Local multilingual MiniLM ranks follow-up questions. No live LLM or automatic speech recognition here. No claim that structural indicators verify understanding, code correctness or whole-book mastery.

The subsequent stricter Stage 15 browser check introduced an ESLint global error after the earlier build. Corrected both browser scripts to reference globalThis and reran lint, build and playback. See STAGE_16_EVALUATION.md.

## Verification

- Targeted tests plus python -m pytest -q --tb=short --deselect=tests/test_database.py::test_migration_cycle passed 230 tests. One prohibited migration rollback test excluded throughout by owner instruction.
- Ruff check and format --check backend tests, pip check, npm run lint, typecheck, build and npm ls --all passed.
- Edge with local test server, isolated worker, production Next and cached speech replay passed practice-check.mjs and recovery-check.mjs.
- Alembic current and check on dev, test and migration_test passed. Frozen SHA-256 checks and tests/check_private.py passed.
- No billable calls, attempts, retries, usage or reservations for this stage. No new balance check. See STAGES_15_19_LIMITATIONS.md for L1–L7, all retained.

## Changes from pre-edit manifest

diff ['backend/main.py', 'backend/models.py', 'frontend/app/library/quiz.tsx', 'frontend/recovery-check.mjs', 'tests/test_database.py']
new ['backend/alembic/versions/0011_practice.py', 'backend/practice.py', 'backend/practice_schema.py', 'docs/STAGE_16_BASELINE.json', 'frontend/app/library/practice.tsx', 'frontend/practice-check.mjs', 'tests/test_practice.py']

Plus this report and docs/STAGE_16_EVALUATION.md.

## Verdict

PASS within the evidence above. Stage 20 remains locked.
