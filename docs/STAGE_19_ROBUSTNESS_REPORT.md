# Failure and integrity evidence

Evidence map by the frozen edge-case order. These are test families, not 36 new individually scored scenarios.

| Cases | Regression evidence and fallback |
|---|---|
| 1–5 | test_catalog, library-check and test_planner validate input and edition, duplicate and missing data handling. |
| 6–10 | test_documents, test_parse, test_insights, test_reading and document-check exercise corrupted and unsupported content, quality boundaries, metadata-only flow and structural locations. |
| 11–17 | test_reading, test_study, test_planner and planner-check exercise range and duration validation, overlap, session lease, impossible deadlines and constrained replanning. |
| 18–22 | test_quiz, test_learning, test_recovery and recovery-check exercise skip, gap feedback, pause, discontinuation, no history and voluntary restart. |
| 23–26 | test_voice, voice-check, test_tutor and test_learning cover audio errors, transcript confirmation, grounded abstention and unread boundaries. OS permission behavior varies. |
| 27–32 | Owner tests and test_gateway, test_insights, test_parse cover denials, malicious suggestions, provider auth, rate limit, timeout, unknown charges and concurrent credit contention. |
| 33–36 | test_gateway, test_identity, test_dashboard, workflow-check, dashboard-check and reading-check cover response loss, unavailable storage, empty histories and interrupted requests. |

Transactions bind validated updates to the authenticated owner. Duplicate graph submissions produce one receipt. Simulated network loss after commit yields the same receipt on retry. Interrupted local work uses savepoint rollback, not schema rollback. Provider submission retries are not assumed safe. Authentication or budget denial produces no new paid traffic.

Evaluation mapping follows ACCEPTANCE_CRITERIA.md. Categories 1–7 use catalog, ingestion, reading and planner regression tests and prior documented evaluation. 8–13 use the AI report and quiz, practice, learning and graph tests. 14–15 use the historical speech sample and offline replay. 16–17 use graph and FSRS tests. 18–21 use interruption, identity, isolation and budget fixtures. 22 uses linked Edge scenarios. Native pronunciation, consented longitudinal calibration, clinical outcomes and independent user feedback remain unmeasured.

Debt review. High impact uncertainties L1 Tamil, L2 live generation and L5 scale persist. Medium L3 lexical coverage, L4 graph generalization, L6 historical manifest and L7 billing attribution persist. See STAGES_15_19_LIMITATIONS.md. Additional medium concerns are no full account erasure workflow, session-local workflow retry keys, stale historical snapshots, browser audio availability, page-scoped export and the dependency advisory. Low severity concerns include first-use model latency and protocol-specific file limits. Informational findings include no Git commit and the excluded migration rollback check. No paid or destructive operation is implied by these follow-ups.