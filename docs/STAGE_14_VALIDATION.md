# Stage 14

## 14.12 Stage 14 acceptance gates

| ID     | Criterion                                                  |
| ------ | ---------------------------------------------------------- |
| S14-01 | Prior baseline preserved                                   |
| S14-02 | Official knowledge graph requirements mapped               |
| S14-03 | Authorized graph domain model implemented                  |
| S14-04 | Persistent graph nodes operational                         |
| S14-05 | Typed graph relationships operational                      |
| S14-06 | Concept extraction retains source evidence                 |
| S14-07 | Candidate relationships independently validated            |
| S14-08 | Unsupported relationships rejected                         |
| S14-09 | Conservative entity resolution verified                    |
| S14-10 | Duplicate nodes and relationships prevented                |
| S14-11 | Meaningful cross-book associations verified                |
| S14-12 | Notes, assessments and memory references integrated        |
| S14-13 | Comprehension and knowledge-gap associations verified      |
| S14-14 | Spoiler-safe graph boundaries enforced                     |
| S14-15 | Authorized graph traversal operational                     |
| S14-16 | Interactive graph frontend operational                     |
| S14-17 | Cross-user graph isolation verified                        |
| S14-18 | Ground-truth graph evaluation documented                   |
| S14-19 | Regression, budget, security and documentation checks pass |
| S14-20 | Stage 15 remains locked                                    |

## A–C | Decision, authorization and requirements

PASS for the scoped requirements below. Owner authorized conditional advancement after the preceding stage passed. The file manifest STAGE_14_BASELINE.json and unchanged frozen specification hashes document the boundary. Existing migrations preserved.

| Requirement | Priority | Stage | Frozen scope | Check |
|---|---|---|---|---|
| FR-M16-001 | MUST | 14 | Concept extraction. Entity relationships. Prerequisite relationships. Cross-book connections. | Inspect entity, prerequisite and cross-book links against cited passages. |
| FR-M16-002 | MUST | 14 | Semantic duplicate identification. Source provenance. Personal concept mastery states. | Review a near-duplicate without losing provenance or overwriting personal state. |
| FR-M16-003 | MUST | 14 | Graph visualization. Searchable personal knowledge. | Search for a concept and open its graph neighborhood. |

## D–L | Implementation, interface and evidence

POST /api/v1/reading/{book}/graph accepts document UUID, edition and stamp. It returns versioned nodes and typed edges with cited sources, prerequisite descendants and personal evidence. Owner-scoped snapshot registration in PostgreSQL 0010_graph allows cross-book comparison after opening each graph. NetworkX checks cycles. React Flow renders a bounded neighborhood with concept search, book and relation selectors. Rebuild from the current authorized corpus on refresh. See PERSONAL_KNOWLEDGE_GRAPH_ARCHITECTURE.md for limits and response errors.

Four new Pytest cases cover resolution and directed graph logic (unit), persistence, owner denial, notes, memory, progress undo and story exposure (integration). Direct runtime probes on dev and test confirmed SELECT and INSERT, UPDATE only on stamp, payload and at, no DELETE or TRUNCATE, two validated foreign keys, primary key and payload check. Edge via Playwright at 390 × 844 verified an incorrect answer, possible gap, search, requires filter and navigation to the source. First node visible in 248 ms on the passing run. An earlier locator timed out on the filter and was corrected to use the combobox role. No production scalability claim.

Reviewed synthetic fixtures only, no independent holdout. English lexical patterns and limited aliases can omit concepts or conflate senses within a document. No live provider graph extraction or provider fixtures. No Stage 14 API requests, charges or reservations. See STAGE_14_EVALUATION.md and STAGE_14_API_BUDGET.md.

## M–P | Regression, quality and files

Backend regression via python -m pytest -q --tb=short passed 227 with zero failures or skips (223 preceding and 4 new). Ruff check and format --check backend tests, python -m pip check, npm run lint, npm run typecheck, npm run build and npm ls --all passed. Alembic current and check on dev, test and migration_test and disposable migration cycles verified. Private file scan and frozen hash comparison passed.

Modified README.md, backend/main.py, backend/models.py, frontend/app/library/quiz.tsx, frontend/package.json, frontend/package-lock.json and tests/test_database.py. Added backend/alembic/versions/0010_graph.py, backend/graph_schema.py, backend/graph.py, tests/test_graph.py, frontend/app/library/graph.tsx and frontend/graph-check.mjs.

New or completed documents in docs include STAGE_14_BASELINE.json and PERSONAL_KNOWLEDGE_GRAPH_ARCHITECTURE.md, GRAPH_ONTOLOGY_AND_RELATIONSHIPS.md, CONCEPT_EXTRACTION_AND_ENTITY_RESOLUTION.md, GRAPH_EVIDENCE_VALIDATION.md, GRAPH_LEARNING_INTEGRATION.md, STAGE_14_EVALUATION.md, STAGE_14_SECURITY.md, STAGE_14_API_BUDGET.md, STAGE_14_VALIDATION.md.

## Q | Evidence keyed to the verbatim checklist

| Gate | Status | Test or inspection and result | Document | Scope limit |
|---|---|---|---|---|
| S14-01 | PASS | Stage 13 suite and manifest, frozen hashes compared | [STAGE_14_VALIDATION.md](STAGE_14_VALIDATION.md) | Local workspace |
| S14-02 | PASS | FR-M16-001 through 003 and frozen stage criterion reconciled | [PERSONAL_KNOWLEDGE_GRAPH_ARCHITECTURE.md](PERSONAL_KNOWLEDGE_GRAPH_ARCHITECTURE.md) | Personal graph only |
| S14-03 | PASS | test_story separates named participants from dependency concepts | [GRAPH_ONTOLOGY_AND_RELATIONSHIPS.md](GRAPH_ONTOLOGY_AND_RELATIONSHIPS.md) | Limited narrative grammar |
| S14-04 | PASS | test_personal refresh and secondary book retrieval, PostgreSQL 0010_graph | [PERSONAL_KNOWLEDGE_GRAPH_ARCHITECTURE.md](PERSONAL_KNOWLEDGE_GRAPH_ARCHITECTURE.md) | Local snapshots |
| S14-05 | PASS | test_story and test_personal cover meets, requires and shared terms | [GRAPH_ONTOLOGY_AND_RELATIONSHIPS.md](GRAPH_ONTOLOGY_AND_RELATIONSHIPS.md) | Explicit relations |
| S14-06 | PASS | test_personal checks six term locations | [CONCEPT_EXTRACTION_AND_ENTITY_RESOLUTION.md](CONCEPT_EXTRACTION_AND_ENTITY_RESOLUTION.md) | Synthetic PDF |
| S14-07 | PASS | test_edges verifies scope and predicate checks | [GRAPH_EVIDENCE_VALIDATION.md](GRAPH_EVIDENCE_VALIDATION.md) | Deterministic grammar |
| S14-08 | PASS | test_edges rejects unsupported text, stale stamp, absent target and cycle | [GRAPH_EVIDENCE_VALIDATION.md](GRAPH_EVIDENCE_VALIDATION.md) | No provider candidates |
| S14-09 | PASS | test_resolution covers normalization, alias, language, ambiguity and nonmatch | [CONCEPT_EXTRACTION_AND_ENTITY_RESOLUTION.md](CONCEPT_EXTRACTION_AND_ENTITY_RESOLUTION.md) | Small dictionary |
| S14-10 | PASS | test_personal repeats graph and checks 12 node and eight edge keys | [STAGE_14_EVALUATION.md](STAGE_14_EVALUATION.md) | Within each version |
| S14-11 | PASS | test_personal finds six shared terms across two books | [STAGE_14_EVALUATION.md](STAGE_14_EVALUATION.md) | Same fixture text |
| S14-12 | PASS | test_personal checks annotation and review references, Edge checks assessment | [GRAPH_LEARNING_INTEGRATION.md](GRAPH_LEARNING_INTEGRATION.md) | Bounded recent IDs |
| S14-13 | PASS | graph-check.mjs observes possible gap after wrong answer | [GRAPH_LEARNING_INTEGRATION.md](GRAPH_LEARNING_INTEGRATION.md) | Single attempt |
| S14-14 | PASS | test_story excludes Ravi before page six, test_personal verifies undo | [STAGE_14_SECURITY.md](STAGE_14_SECURITY.md) | Confirmed reader boundaries |
| S14-15 | PASS | test_edges checks chained descendants, Edge follows prerequisite | [GRAPH_ONTOLOGY_AND_RELATIONSHIPS.md](GRAPH_ONTOLOGY_AND_RELATIONSHIPS.md) | No causal inference |
| S14-16 | PASS | graph-check.mjs renders, searches, filters and navigates in Edge | [STAGE_14_EVALUATION.md](STAGE_14_EVALUATION.md) | One mobile viewport |
| S14-17 | PASS | test_personal denies second account with 404 | [STAGE_14_SECURITY.md](STAGE_14_SECURITY.md) | Two local accounts |
| S14-18 | PASS | Six reviewed terms, relation and provenance cases, browser timing | [STAGE_14_EVALUATION.md](STAGE_14_EVALUATION.md) | Development fixtures |
| S14-19 | PASS | Regression, migration, privilege, budget and private scan evidence above | [STAGE_14_VALIDATION.md](STAGE_14_VALIDATION.md) | Local environment |
| S14-20 | PASS | Manifest diff checked for Stage 14 scope | [STAGE_14_VALIDATION.md](STAGE_14_VALIDATION.md) | Await authorization |

## R–T | Frozen acceptance, limitations and control

Trace personal graph links and distinguish narrative entities from conceptual prerequisites. PASS within the evidence and limits above. No authorization carries over for paid API usage. Stage 15 stayed locked through certification. Stop and await owner approval.
