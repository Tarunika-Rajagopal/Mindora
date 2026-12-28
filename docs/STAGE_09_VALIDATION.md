# Stage 9

## 9.11 Stage 9 acceptance gates

| ID    | Criterion                                                  |
| ----- | ---------------------------------------------------------- |
| S9-01 | Previous verified baseline preserved                       |
| S9-02 | Official Stage 9 requirements mapped                       |
| S9-03 | Authorized source eligibility enforced                     |
| S9-04 | Source-grounded chunking operational                       |
| S9-05 | Embedding model and index versions recorded                |
| S9-06 | Lexical retrieval operational                              |
| S9-07 | Semantic retrieval operational                             |
| S9-08 | Hybrid retrieval and deterministic fusion verified         |
| S9-09 | Owner and book filters enforced before retrieval           |
| S9-10 | Source and reading boundaries enforced                     |
| S9-11 | Stale indexes invalidated                                  |
| S9-12 | Bounded evidence packages constructed                      |
| S9-13 | Sarvam grounded-answer adapter implemented                 |
| S9-14 | Unsupported and fabricated citations rejected              |
| S9-15 | Insufficient-evidence abstention verified                  |
| S9-16 | Prompt-injection safeguards evaluated                      |
| S9-17 | Actual text-assistant frontend operational                 |
| S9-18 | Retrieval and answer evaluation documented                 |
| S9-19 | Budget, regression, security and documentation checks pass |
| S9-20 | Stage 10 remains locked                                    |

## A–C | Authority, baseline and trace

Owner authorized automatic progression after Stage 8 certification. Snapshot STAGE_09_BASELINE.json covers the prior 167 files. Four original specification hashes matched before work. Previous 177 tests passed at the preceding gate. No change to the roadmap, prior migrations or approved modules.

| ID | Priority | Stage | Requirement | Check |
|---|---|---|---|---|
| FR-M06-005 | MUST | 9 | Selected-text explanation. | Explanation cites the selection. |
| FR-M07-001 | MUST | 9 | Contextual doubt clarification. Source-grounded book explanations. Selected-passage explanations. | Resolve a selected passage using only its authorized context. |
| FR-M07-002 | MUST | 9 | Simplified explanations. Real-life examples. | Simplification preserves meaning and labels illustrative examples. |
| FR-M07-003 | MUST | 9 | Multilingual explanations. Source citations. Book-specific context. | A requested language retains resolvable references to the same book. |
| FR-M07-004 | MUST | 9 | Insufficient-evidence handling. | An unanswerable question elicits an evidence gap. |

## D–G | Implementation, architecture, data and API

Library reading notebook → Ask about this book. A guarded POST /api/v1/reading/{book}/ask accepts one chosen entry or open document, edition, version stamp, question, level and language. The response includes evidence and a bounded teaching frame or abstention. Ownership and current progress precede lexical and dense retrieval. The temporary index rebuilds on each request. Existing PostgreSQL state remains authoritative. No new table or vector service. Alembic upgrade head, current and check passed for dev, test and migration_test at 0007_study. Disposable downgrade, reapply, constraints and role checks ran through the regression suite.

## H–L | Verification and accounting

See STAGE_09_EVALUATION.md for measured results and STAGE_09_SECURITY.md for ownership testing. The local path uses multilingual embeddings and extractive generation. The optional model chooses evidence via constrained structured output. Sarvam tested with injected HTTP fixtures only. No live call, billable token, credit consumption or account lookup. No general translation, entailment or unrestricted generative quality claim.

## M–P | Regression and inventory

python -m pytest -q --tb=short passed 190 in 65.31 s, including all 177 previous and 13 new checks. Ruff lint and formatting passed for 70 files and python -m pip check reported no broken requirements. Frontend typecheck, production build and npm ls --all passed.

Added backend/retrieval.py, backend/tutor.py, frontend/tutor-check.mjs, tests/setup_minilm.py, tests/evaluate_tutor.py and tests/test_tutor.py. Modified backend/main.py, backend/requirements.txt, backend/insights/provider.py and frontend/app/library/reading.tsx. Added docs/STAGE_09_BASELINE.json, docs/STAGE_09_VALIDATION.md and the eight guides under docs referenced below. The pinned public model files are local and ignored.

## Q | Gate evidence

The original checklist stands above. Test functions refer to tests/test_tutor.py.

| Gate | Status | Evidence or test | Guide | Limitation |
|---|---|---|---|---|
| S9-01 | PASS | Manifest and full regression | [RAG_ARCHITECTURE](RAG_ARCHITECTURE.md) | Local Windows stack |
| S9-02 | PASS | Frozen table above | [READING_ASSISTANT_ARCHITECTURE](READING_ASSISTANT_ARCHITECTURE.md) | Stage 9 scope |
| S9-03 | PASS | test_tutor scopes entries and confirms pages | [RAG_ARCHITECTURE](RAG_ARCHITECTURE.md) | Conservative eligibility |
| S9-04 | PASS | test_offsets checks final words and offsets | [CHUNKING_AND_EMBEDDING_POLICY](CHUNKING_AND_EMBEDDING_POLICY.md) | May split long code |
| S9-05 | PASS | setup_minilm.py verifies both files | [CHUNKING_AND_EMBEDDING_POLICY](CHUNKING_AND_EMBEDDING_POLICY.md) | CPU AVX2 build |
| S9-06 | PASS | evaluate_tutor.py BM25 | [HYBRID_RETRIEVAL_ENGINE](HYBRID_RETRIEVAL_ENGINE.md) | Tiny corpus |
| S9-07 | PASS | evaluate_tutor.py actual 384-D embeddings | [CHUNKING_AND_EMBEDDING_POLICY](CHUNKING_AND_EMBEDDING_POLICY.md) | One Tamil query |
| S9-08 | PASS | evaluate_tutor.py RRF ranks | [HYBRID_RETRIEVAL_ENGINE](HYBRID_RETRIEVAL_ENGINE.md) | Heuristic thresholds |
| S9-09 | PASS | test_tutor other account and book | [STAGE_09_SECURITY](STAGE_09_SECURITY.md) | App principal boundary |
| S9-10 | PASS | test_tutor moves position and withdraws | [RAG_ARCHITECTURE](RAG_ARCHITECTURE.md) | Depends on truthful claims |
| S9-11 | PASS | test_tutor deletion invalidates source | [RAG_ARCHITECTURE](RAG_ARCHITECTURE.md) | Rebuild cost |
| S9-12 | PASS | test_safety and build bounds | [ANSWER_EVIDENCE_VALIDATION](ANSWER_EVIDENCE_VALIDATION.md) | 96 chunks and 3 candidates |
| S9-13 | PASS | test_adapter transport and structured pick | [STAGE_09_API_BUDGET](STAGE_09_API_BUDGET.md) | No live request |
| S9-14 | PASS | test_adapter invented and foreign outputs | [ANSWER_EVIDENCE_VALIDATION](ANSWER_EVIDENCE_VALIDATION.md) | Exact sentences only |
| S9-15 | PASS | test_near_misses and test_safety | [STAGE_09_EVALUATION](STAGE_09_EVALUATION.md) | Finite cue list |
| S9-16 | PASS | test_safety and evaluation override case | [STAGE_09_SECURITY](STAGE_09_SECURITY.md) | No general guarantee |
| S9-17 | PASS | frontend/tutor-check.mjs | [READING_ASSISTANT_ARCHITECTURE](READING_ASSISTANT_ARCHITECTURE.md) | Edge only |
| S9-18 | PASS | tests/evaluate_tutor.py | [STAGE_09_EVALUATION](STAGE_09_EVALUATION.md) | Development examples |
| S9-19 | PASS | Full suite, audit and privacy checks | [STAGE_09_API_BUDGET](STAGE_09_API_BUDGET.md) | Balance unverified |
| S9-20 | PASS | Inventory through certification | [RAG_ARCHITECTURE](RAG_ARCHITECTURE.md) | Conditional release |

## R–T | Official criteria, limits and decision

PASS for cited answers, absent evidence and position-limited retrieval. Edge used the same selected EPUB line for English and Tamil, opened its citation, refused an unrelated question and cleared the thread. Sample image .local/stage7/tutor.png remains private. The browser selector and unused fixture bindings were corrected during test development. Final npm run lint and all eight Edge checks passed from frontend (tutor, study, auth, library, document, insight, planner and reading). Final spec comparisons passed and python tests/check_private.py found no matches across 183 Git-visible files and 108 build artifacts.

Scope is limited to local supported teaching frames, CPU inference, partial coverage of difficult questions and fixture-tested provider selection. The stage's frozen criteria do not require a live paid text model. No paid or unrestricted multilingual generation certification. Stage 10 locked until this gate passed, then released under the owner's sequential authorization.
