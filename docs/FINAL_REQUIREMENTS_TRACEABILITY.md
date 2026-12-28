# Frozen acceptance trace

Each verification uses the stage report corresponding to the original stage column, the named test family and the Stage 20 browser and regression run. NFRs have no separate frozen module IDs. Evidence includes historical Stage 10 live samples and replay only. Local scope includes the limitations column. No independent certification or per-feature scientific validity is implied.

|Requirement|Module|Original stage|Implementation|Tests|Acceptance observation|Verification|Limits|Verdict|
|---|---|---|---|---|---|---|---|---|
|FR-M01-001|M01|5|backend/insights/core.py|tests/test_insights.py|A concept or ISBN can start the flow without prior profiling.|Local|Local templates, optional speech unverified|PASS within scope|
|FR-M01-002|M01|5|backend/insights/core.py|tests/test_insights.py|Benefits are conditional and tailored to the supplied goal.|Local|Local templates, optional speech unverified|PASS within scope|
|FR-M01-003|M01|5|backend/insights/core.py|tests/test_insights.py|Generated lines carry no false attribution.|Local|Local templates, optional speech unverified|PASS within scope|
|FR-M01-004|M01|5|backend/insights/core.py|tests/test_insights.py|Opting out produces no speech call.|Optional|Local templates, optional speech unverified|N/A optional|
|FR-M01-005|M01|5|backend/insights/core.py|tests/test_insights.py|Encouragement refers to the selected book.|Local|Local templates, optional speech unverified|PASS within scope|
|FR-M01-006|M01|5|backend/insights/core.py|tests/test_insights.py|Try a new user with a chosen title and no history.|Local|Local templates, optional speech unverified|PASS within scope|
|FR-M02-001|M02|6|backend/planner/engine.py|tests/test_planner.py|Reject missing extent, invalid dates and negative minutes.|Local|Pace estimates depend on user data|PASS within scope|
|FR-M02-002|M02|6|backend/planner/engine.py|tests/test_planner.py|Show the pace basis and separate reading, assessment and revision minutes.|Local|Pace estimates depend on user data|PASS within scope|
|FR-M02-003|M02|6|backend/planner/engine.py|tests/test_planner.py|Recompute after a missed day and expose an infeasible target with an alternative.|Local|Pace estimates depend on user data|PASS within scope|
|FR-M03-001|M03|6|backend/planner/api.py|tests/test_planner.py|Two concurrent journeys keep separate deadlines and preferences.|Local|Explicit confirmation|PASS within scope|
|FR-M03-002|M03|6|backend/planner/api.py|tests/test_planner.py|Summed daily minutes stay within capacity.|Local|Explicit confirmation|PASS within scope|
|FR-M03-003|M03|6|backend/planner/api.py|tests/test_planner.py|Switch states and verify each saved position.|Local|Explicit confirmation|PASS within scope|
|FR-M03-004|M03|6|backend/planner/api.py|tests/test_planner.py|Conflicting priorities produce a feasible split or a visible conflict.|Local|Explicit confirmation|PASS within scope|
|FR-M04-001|M04|3|backend/catalog/domain.py, backend/ingestion/extract.py|tests/test_catalog.py, tests/test_documents.py|Title, author and ISBN searches return identifiable candidates.|Local|32 units, OCR quality varies|PASS within scope|
|FR-M04-002|M04|4|backend/catalog/domain.py, backend/ingestion/extract.py|tests/test_catalog.py, tests/test_documents.py|Each supported file yields referenced units or an explicit extraction error.|Local|32 units, OCR quality varies|PASS within scope|
|FR-M04-003|M04|3,4|backend/catalog/domain.py, backend/ingestion/extract.py|tests/test_catalog.py, tests/test_documents.py|Stage 3 saves the record without a lookup match or file. Stage 4 links an authorized document to that same record without creating a duplicate.|Local|32 units, OCR quality varies|PASS within scope|
|FR-M04-004|M04|4|backend/catalog/domain.py, backend/ingestion/extract.py|tests/test_catalog.py, tests/test_documents.py|A photo yields reviewable text or a correction request.|Local|32 units, OCR quality varies|PASS within scope|
|FR-M04-005|M04|3,4|backend/catalog/domain.py, backend/ingestion/extract.py|tests/test_catalog.py, tests/test_documents.py|Persist a sample chapter with edition, source and location.|Local|32 units, OCR quality varies|PASS within scope|
|FR-M05-001|M05|5|backend/insights/core.py|tests/test_insights.py|Each listed category selects a policy from the genre table.|Local|Sparse metadata may be unknown|PASS within scope|
|FR-M05-002|M05|5|backend/insights/core.py|tests/test_insights.py|Manual choice works without classification.|Local|Sparse metadata may be unknown|PASS within scope|
|FR-M05-003|M05|5|backend/insights/core.py|tests/test_insights.py|Display a suggestion that the reader can reject.|Optional|Sparse metadata may be unknown|PASS within scope|
|FR-M05-004|M05|5|backend/insights/core.py|tests/test_insights.py|A later override supersedes classification.|Local|Sparse metadata may be unknown|PASS within scope|
|FR-M05-005|M05|5|backend/insights/core.py|tests/test_insights.py|Compare question, explanation, graph, recap and intensity across genres.|Local|Sparse metadata may be unknown|PASS within scope|
|FR-M06-001|M06|7|backend/reading/api.py, backend/study.py|tests/test_reading.py, tests/test_study.py|Open both formats and navigate on desktop and mobile.|Local|PDF page-level anchors|PASS within scope|
|FR-M06-002|M06|7|backend/reading/api.py, backend/study.py|tests/test_reading.py, tests/test_study.py|Reopen the saved position after closing.|Local|PDF page-level anchors|PASS within scope|
|FR-M06-003|M06|8|backend/reading/api.py, backend/study.py|tests/test_reading.py, tests/test_study.py|Restore saved marks at the selected text.|Local|PDF page-level anchors|PASS within scope|
|FR-M06-004|M06|7,8|backend/reading/api.py, backend/study.py|tests/test_reading.py, tests/test_study.py|A completed session updates visible progress once.|Local|PDF page-level anchors|PASS within scope|
|FR-M06-005|M06|9|backend/reading/api.py, backend/study.py|tests/test_reading.py, tests/test_study.py|Explanation cites the selection.|Local|PDF page-level anchors|PASS within scope|
|FR-M06-006|M06|10|backend/reading/api.py, backend/study.py|tests/test_reading.py, tests/test_study.py|Read-aloud runs only on request.|Optional|PDF page-level anchors|PASS within scope|
|FR-M07-001|M07|9|backend/tutor.py, backend/retrieval.py|tests/test_tutor.py|Resolve a selected passage using only its authorized context.|Local|Extractive frames|PASS within scope|
|FR-M07-002|M07|9|backend/tutor.py, backend/retrieval.py|tests/test_tutor.py|Simplification preserves meaning and labels illustrative examples.|Local|Extractive frames|PASS within scope|
|FR-M07-003|M07|9|backend/tutor.py, backend/retrieval.py|tests/test_tutor.py|A requested language retains resolvable references to the same book.|Local|Extractive frames|PASS within scope|
|FR-M07-004|M07|9|backend/tutor.py, backend/retrieval.py|tests/test_tutor.py|An unanswerable question elicits an evidence gap.|Local|Extractive frames|PASS within scope|
|FR-M08-001|M08|10|backend/voice.py, backend/speech.py|tests/test_voice.py|Transcribe a question, preserve follow-up context and speak only a validated reply.|Local|Replayed provider, Tamil errors|PASS within scope|
|FR-M08-002|M08|10|backend/voice.py, backend/speech.py|tests/test_voice.py|Save a confirmed voice note to the intended book.|Local|Replayed provider, Tamil errors|PASS within scope|
|FR-M08-003|M08|10,11|backend/voice.py, backend/speech.py|tests/test_voice.py|Attach a confirmed oral response to the intended question.|Local|Replayed provider, Tamil errors|PASS within scope|
|FR-M08-004|M08|10|backend/voice.py, backend/speech.py|tests/test_voice.py|A confirmed spoken range updates only its journey.|Local|Replayed provider, Tamil errors|PASS within scope|
|FR-M08-005|M08|10|backend/voice.py, backend/speech.py|tests/test_voice.py|Test all three language modes and disable speech to exercise text fallback.|Local|Replayed provider, Tamil errors|PASS within scope|
|FR-M09-001|M09|8|backend/study.py|tests/test_study.py|A typed entry persists.|Local|Small synonym dictionary|PASS within scope|
|FR-M09-002|M09|10|backend/study.py|tests/test_study.py|A voice entry retains the confirmed transcript.|Local|Small synonym dictionary|PASS within scope|
|FR-M09-003|M09|8|backend/study.py|tests/test_study.py|Retrieve marks by book and concept without cross-book leakage.|Local|Small synonym dictionary|PASS within scope|
|FR-M09-004|M09|8|backend/study.py|tests/test_study.py|Search locates a sourced note and flags a paraphrase without merging.|Local|Small synonym dictionary|PASS within scope|
|FR-M09-005|M09|8|backend/study.py|tests/test_study.py|Edit, export and delete an owned entry and verify its absence in subsequent searches.|Local|Small synonym dictionary|PASS within scope|
|FR-M10-001|M10|7|backend/reading/api.py|tests/test_reading.py|Accept a valid manual session.|Local|Self-reported time|PASS within scope|
|FR-M10-002|M10|10|backend/reading/api.py|tests/test_reading.py|Confirm spoken progress before changing the record.|Local|Self-reported time|PASS within scope|
|FR-M10-003|M10|7|backend/reading/api.py|tests/test_reading.py|Reject reversed ranges, negative time and mismatched editions.|Local|Self-reported time|PASS within scope|
|FR-M10-004|M10|7|backend/reading/api.py|tests/test_reading.py|Reconnecting and replaying the same offline entry credits it once.|Local|Self-reported time|PASS within scope|
|FR-M11-001|M11|11|backend/quiz.py|tests/test_quiz.py|Offer after five completed pages or the configured unit without blocking reading.|Local|English word restoration|PASS within scope|
|FR-M11-002|M11|11|backend/quiz.py|tests/test_quiz.py|Present each written format with an evidence reference.|Local|English word restoration|PASS within scope|
|FR-M11-003|M11|11|backend/quiz.py|tests/test_quiz.py|A declined oral option leaves written input available.|Optional|English word restoration|PASS within scope|
|FR-M11-004|M11|11|backend/quiz.py|tests/test_quiz.py|A prior mistake influences the next eligible question and appears with correction in history.|Local|English word restoration|PASS within scope|
|FR-M12-001|M12|12|backend/learning.py|tests/test_learning.py|Tie each suspected gap to a response and distinguish missing prerequisites.|Local|Sparse observations|PASS within scope|
|FR-M12-002|M12|12|backend/learning.py|tests/test_learning.py|Retrieve a supporting passage, explain and retest the concept.|Local|Sparse observations|PASS within scope|
|FR-M12-003|M12|12|backend/learning.py|tests/test_learning.py|Record separate evidence for recognition and unaided explanation.|Local|Sparse observations|PASS within scope|
|FR-M13-001|M13|12|backend/learning.py, backend/tutor.py|tests/test_learning.py, tests/test_tutor.py|Check characters, links and event order against revealed scenes.|Local|Narrow narrative grammar|PASS within scope|
|FR-M13-002|M13|12|backend/learning.py, backend/tutor.py|tests/test_learning.py, tests/test_tutor.py|Verify no later fact in recap, question, retrieved evidence or final answer.|Local|Narrow narrative grammar|PASS within scope|
|FR-M14-001|M14|13|backend/memory.py|tests/test_memory.py|A dated response affects only its concept and results in a reproducible due date.|Local|No longitudinal calibration|PASS within scope|
|FR-M14-002|M14|13|backend/memory.py|tests/test_memory.py|A limited review window selects prioritized items within available minutes.|Local|No longitudinal calibration|PASS within scope|
|FR-M14-003|M14|13|backend/memory.py|tests/test_memory.py|An unseen concept shows uncertainty without a precise estimate.|Local|No longitudinal calibration|PASS within scope|
|FR-M15-001|M15|15|backend/recovery.py|tests/test_recovery.py|A qualifying gap offers a neutral restart at the saved position.|Local|Local audio voice required|PASS within scope|
|FR-M15-002|M15|15|backend/recovery.py|tests/test_recovery.py|Declining the check leaves recall unchanged.|Optional|Local audio voice required|PASS within scope|
|FR-M15-003|M15|15|backend/recovery.py|tests/test_recovery.py|A missed concept informs an authorized audio recap and remaining schedule.|Local|Local audio voice required|PASS within scope|
|FR-M15-004|M15|15|backend/recovery.py|tests/test_recovery.py|Suppress recovery for paused or discontinued journeys.|Local|Local audio voice required|PASS within scope|
|FR-M16-001|M16|14|backend/graph.py|tests/test_graph.py|Inspect entity, prerequisite and cross-book links against cited passages.|Local|Limited lexical coverage|PASS within scope|
|FR-M16-002|M16|14|backend/graph.py|tests/test_graph.py|Review a near-duplicate without losing provenance or overwriting personal state.|Local|Limited lexical coverage|PASS within scope|
|FR-M16-003|M16|14|backend/graph.py|tests/test_graph.py|Search for a concept and open its graph neighborhood.|Local|Limited lexical coverage|PASS within scope|
|FR-M17-001|M17|16|backend/practice.py|tests/test_practice.py|Match an exercise or scenario to the chosen genre and goal.|Local|Code never executed|PASS within scope|
|FR-M17-002|M17|16|backend/practice.py|tests/test_practice.py|Evaluate a practical decision and offer an appropriate reflection.|Local|Code never executed|PASS within scope|
|FR-M18-001|M18|16|backend/practice.py|tests/test_practice.py|Declining leaves book completion intact.|Optional|Manual oral transcript|PASS within scope|
|FR-M18-002|M18|16|backend/practice.py|tests/test_practice.py|Compare written and spoken teach-back with a relevant follow-up and separate recall and use judgments.|Local|Manual oral transcript|PASS within scope|
|FR-M18-003|M18|16|backend/practice.py|tests/test_practice.py|Report supported gaps and suggest review without assuming mastery.|Local|Manual oral transcript|PASS within scope|
|FR-M19-001|M19|17|backend/dashboard.py|tests/test_dashboard.py|Compare two books, their session counts and time with saved records.|Local|One library page|PASS within scope|
|FR-M19-002|M19|17|backend/dashboard.py|tests/test_dashboard.py|Open the corresponding assessment, revision, graph and learning records.|Local|One library page|PASS within scope|
|FR-M19-003|M19|17|backend/dashboard.py|tests/test_dashboard.py|Check that encouragement and export match the owner’s history.|Local|One library page|PASS within scope|
|FR-M20-001|M20|18|backend/gateway.py, backend/transport.py|tests/test_gateway.py, tests/test_insights.py|A proposed action goes through the gateway and cannot override Python.|Local|Process-local provider health|PASS within scope|
|FR-M20-002|M20|18|backend/gateway.py, backend/transport.py|tests/test_gateway.py, tests/test_insights.py|A reservation prevents a competing request from exceeding the cap.|Local|Process-local provider health|PASS within scope|
|FR-M20-003|M20|18|backend/gateway.py, backend/transport.py|tests/test_gateway.py, tests/test_insights.py|Simulate an outage and verify bounded attempts and single recovery.|Local|Process-local provider health|PASS within scope|
|FR-M20-004|M20|18|backend/gateway.py, backend/transport.py|tests/test_gateway.py, tests/test_insights.py|Deny wrong-owner, unsupported and future-context actions and inspect redacted audit reasons.|Local|Process-local provider health|PASS within scope|
|NFR-001|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Secure authentication.|Local checks|See security report|PASS within scope|
|NFR-002|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Backend authorization.|Local checks|See security report|PASS within scope|
|NFR-003|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|User-specific content isolation.|Local checks|See security report|PASS within scope|
|NFR-004|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Book-specific retrieval boundaries.|Local checks|See security report|PASS within scope|
|NFR-005|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Secure credential management.|Local checks|See security report|PASS within scope|
|NFR-006|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|File upload validation.|Local checks|See security report|PASS within scope|
|NFR-007|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Protection against malicious document instructions.|Local checks|See security report|PASS within scope|
|NFR-008|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Input validation.|Local checks|See security report|PASS within scope|
|NFR-009|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Rate limiting.|Local checks|See security report|PASS within scope|
|NFR-010|Cross-cutting|No individual assignment|backend/study.py and frontend/app/library|tests/test_study.py and Stage 19 regression|Data deletion and export.|Local checks|Annotation deletion, per-page exports only|PASS within scope|
|NFR-011|Cross-cutting|No individual assignment|backend/reading/api.py and frontend/app/library|tests/test_reading.py and Stage 19 regression|Reproducible calculations.|Local checks|See limitations|PASS within scope|
|NFR-012|Cross-cutting|No individual assignment|backend/reading/api.py and frontend/app/library|tests/test_reading.py and Stage 19 regression|Idempotent state updates where required.|Local checks|See limitations|PASS within scope|
|NFR-013|Cross-cutting|No individual assignment|backend/reading/api.py and frontend/app/library|tests/test_reading.py and Stage 19 regression|Safe handling of interruptions.|Local checks|See limitations|PASS within scope|
|NFR-014|Cross-cutting|No individual assignment|backend/reading/api.py and frontend/app/library|tests/test_reading.py and Stage 19 regression|Duplicate session prevention.|Local checks|See limitations|PASS within scope|
|NFR-015|Cross-cutting|No individual assignment|backend/reading/api.py and frontend/app/library|tests/test_reading.py and Stage 19 regression|Graceful degradation.|Local checks|See limitations|PASS within scope|
|NFR-016|Cross-cutting|No individual assignment|backend/reading/api.py and frontend/app/library|tests/test_reading.py and Stage 19 regression|Reliable persisted reading progress.|Local checks|See limitations|PASS within scope|
|NFR-017|Cross-cutting|No individual assignment|backend/reading/api.py and frontend/app/library|tests/test_reading.py and Stage 19 regression|Recovery after AI service failures.|Local checks|See limitations|PASS within scope|
|NFR-018|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|Responsive desktop and mobile support.|Local checks|See limitations|PASS within scope|
|NFR-019|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|Clear learning workflows.|Local checks|See limitations|PASS within scope|
|NFR-020|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|Accessible text and controls.|Local checks|See limitations|PASS within scope|
|NFR-021|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|Minimal reading interruptions.|Local checks|See limitations|PASS within scope|
|NFR-022|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|Optional quizzes and notifications.|Local checks|See limitations|PASS within scope|
|NFR-023|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|User-controlled learning intensity.|Local checks|See limitations|PASS within scope|
|NFR-024|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|Informative loading and error states.|Local checks|See limitations|PASS within scope|
|NFR-025|Cross-cutting|No individual assignment|backend/dashboard.py and frontend/app/library|tests/test_dashboard.py and Stage 19 regression|Responsive interactive reading.|Local checks|See limitations|PASS within scope|
|NFR-026|Cross-cutting|No individual assignment|backend/tutor.py and frontend/app/library|tests/test_tutor.py and Stage 19 regression|Background ingestion for large documents.|Local checks|See limitations|PASS within scope|
|NFR-027|Cross-cutting|No individual assignment|backend/tutor.py and frontend/app/library|tests/test_tutor.py and Stage 19 regression|Caching.|Local checks|See limitations|PASS within scope|
|NFR-028|Cross-cutting|No individual assignment|backend/tutor.py and frontend/app/library|tests/test_tutor.py and Stage 19 regression|Efficient retrieval.|Local checks|See limitations|PASS within scope|
|NFR-029|Cross-cutting|No individual assignment|backend/tutor.py and frontend/app/library|tests/test_tutor.py and Stage 19 regression|Controlled LLM context sizes.|Local checks|See limitations|PASS within scope|
|NFR-030|Cross-cutting|No individual assignment|backend/tutor.py and frontend/app/library|tests/test_tutor.py and Stage 19 regression|Streaming where appropriate.|Local checks|No streaming required for bounded local text|N/A conditional|
|NFR-031|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Source citations.|Local checks|See limitations|PASS within scope|
|NFR-032|Cross-cutting|No individual assignment|backend/planner/engine.py and frontend/app/library|tests/test_planner.py and Stage 19 regression|Schedule calculation explanations.|Local checks|See limitations|PASS within scope|
|NFR-033|Cross-cutting|No individual assignment|backend/memory.py and frontend/app/library|tests/test_memory.py and Stage 19 regression|Revision recommendation explanations.|Local checks|See limitations|PASS within scope|
|NFR-034|Cross-cutting|No individual assignment|backend/practice.py and frontend/app/library|tests/test_practice.py and Stage 19 regression|Assessment rubrics.|Local checks|See limitations|PASS within scope|
|NFR-035|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Visible uncertainty where appropriate.|Local checks|See limitations|PASS within scope|
|NFR-036|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Auditable data and decisions.|Local checks|See limitations|PASS within scope|
|NFR-037|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Minimize unnecessary external processing.|Local checks|See limitations|PASS within scope|
|NFR-038|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Obtain appropriate permission for user uploads.|Local checks|See limitations|PASS within scope|
|NFR-039|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Avoid sending unrelated private content to AI providers.|Local checks|See limitations|PASS within scope|
|NFR-040|Cross-cutting|No individual assignment|backend/gateway.py and frontend/app/library|tests/test_gateway.py and Stage 19 regression|Keep reading histories, notes and assessments private.|Local checks|See limitations|PASS within scope|