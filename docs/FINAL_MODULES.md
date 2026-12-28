# Module evidence

Module contracts carried forward from the frozen registry. See FINAL_REQUIREMENTS_TRACEABILITY.md for individual observations. Each module passed the stated local scope, subject to its limitations.

## M01 — BOOK MOTIVATION ENGINE

- Inputs — Book identifiers, description or concept and optional goals.
- Expected output — Personal benefit statement and original encouragement.
- Dependencies — User selection, M04 when available.
- Failure behavior — With only a title, qualify uncertainty and request details for specific claims.
- Authority and security — Python preserves selection. Label generated quotes as original and limit external context.

Readers may lack a reason to start. Explain the chosen book's potential value and encourage completion.

Implementation in backend/insights/core.py. Book-specific goals and sourced motivation. Local rules with optional Sarvam choice. Regression evidence in tests/test_insights.py. Local templates, optional speech unverified.

## M02 — ADAPTIVE READING PLANNER

- Inputs — Extent, completed units, deadline or duration, minutes and observed pace.
- Expected output — Daily targets, reserves and feasibility explanation.
- Dependencies — Journey extent and time preferences, later session records.
- Failure behavior — Flag missing pace assumptions or invalid dates and offer revised constraints.
- Authority and security — Python calculates every target from owner-scoped records.

Deadlines can exceed reading capacity. Plan feasible reading and revision across available days.

Implementation in backend/planner/engine.py. Offset and daily capacity constraints. Deterministic planner. Regression evidence in tests/test_planner.py. Pace estimates depend on user data.

## M03 — MULTI-BOOK JOURNEY MANAGER

- Inputs — Book IDs, states, priorities, deadlines and daily minutes.
- Expected output — Per-book shares and lifecycle states.
- Dependencies — M02, user library.
- Failure behavior — Expose conflicts and request reprioritization without erasing progress.
- Authority and security — Python enforces ownership and aggregate limits.

Separate plans can double-book time. Coordinate independent journeys within one budget.

Implementation in backend/planner/api.py. Joint schedule and state changes. Deterministic planner. Regression evidence in tests/test_planner.py. Explicit confirmation.

## M04 — HYBRID BOOK INGESTION

- Inputs — Search terms, manual metadata, files or photographs and permission.
- Expected output — Edition candidates or a manual metadata record (Stage 3) and, when authorized content is supplied, linked structured text (Stage 4) with page or chapter references.
- Dependencies — Metadata sources, permission and private storage.
- Failure behavior — Quarantine invalid files and offer correction for uncertain extraction.
- Authority and security — Python checks files and permissions before extraction. Treat text as untrusted.

Book identity and usable text can diverge. Identify editions and acquire authorized, traceable material.

Implementation in backend/catalog/domain.py. Manual editions and validated uploads. Open Library, local extraction and optional document service. Regression evidence in tests/test_catalog.py and tests/test_documents.py. 32 units, OCR quality varies.

## M05 — GENRE INTELLIGENCE ENGINE

- Inputs — Genre choice, metadata and intensity.
- Expected output — Overridable learning policy.
- Dependencies — M04 metadata or manual choice.
- Failure behavior — Ask for selection when classification is ambiguous.
- Authority and security — Python honors owner override over model suggestions.

Different genres call for different learning styles. Adapt explanations, intensity and assessment to genre.

Implementation in backend/insights/core.py. Genre suggestion and override. Rules and optional Sarvam classification. Regression evidence in tests/test_insights.py. Sparse metadata may be unknown.

## M06 — DIGITAL READING WORKSPACE

- Inputs — Authorized PDF or EPUB, position, selection and session.
- Expected output — Rendered book, saved location, annotations and assistance.
- Dependencies — M04, M09 for annotations, M07 and M08 for assistance.
- Failure behavior — Keep last confirmed position on render or sync failure.
- Authority and security — Python validates book access and saved locations. Isolate document content.

Digital readers lose position and context. Provide responsive reading with persistent navigation and learning tools.

Implementation in backend/reading/api.py. Positions and anchored notes. Local rendering. Regression evidence in tests/test_reading.py and tests/test_study.py. PDF page-level anchors.

## M07 — AI TEXT LEARNING ASSISTANT

- Inputs — Question, selection, language and permitted passages.
- Expected output — Cited explanation or explicit evidence gap.
- Dependencies — M04, current reading boundary and retrieval.
- Failure behavior — Withhold unsupported claims and request an excerpt.
- Authority and security — Python filters by user, edition and position before retrieval and validates references.

Readers need reliable passage clarification. Answer multilingual questions from authorized evidence.

Implementation in backend/tutor.py. Bounded citations and abstention. Local MiniLM plus optional validated chat selection. Regression evidence in tests/test_tutor.py. Extractive frames.

## M08 — AI VOICE LEARNING ASSISTANT

- Inputs — Permitted audio, language, book and intended action.
- Expected output — Transcript, validated spoken or text reply and proposed update.
- Dependencies — M07, progress and notes controls, M11 for oral assessment.
- Failure behavior — Offer editable text when speech fails or permission is denied.
- Authority and security — Python checks consent and validates state changes. Confirm ambiguous transcripts.

Speech and mixed-language study need accessible alternatives. Support spoken tutoring, capture and responses.

Implementation in backend/voice.py. Confirmed speech and corrections. Sarvam voice adapters with editable transcripts. Regression evidence in tests/test_voice.py. Replayed provider, Tamil errors.

## M09 — INTELLIGENT NOTES MANAGER

- Inputs — Text, audio, selections, locations and book ID.
- Expected output — Editable, searchable and exportable annotations.
- Dependencies — M06 or physical references, M08 for speech.
- Failure behavior — Preserve distinct entries when matches are uncertain.
- Authority and security — Python checks ownership for every operation. Similarity only suggests duplicates.

Annotations become fragmented across books. Organize and retrieve source-linked personal annotations.

Implementation in backend/study.py. Scoped notes, search and deletion. Local tags and lexical equivalents. Regression evidence in tests/test_study.py. Small synonym dictionary.

## M10 — PHYSICAL READING TRACKER

- Inputs — Edition, start and end, duration, manual or spoken report.
- Expected output — Validated session and synchronized progress.
- Dependencies — M04 identity, M08 for speech.
- Failure behavior — Queue offline updates privately and flag edition conflicts.
- Authority and security — Python verifies owner, range and duplicate identifiers.

Offline print reading lacks synchronized records. Track physical sessions independently of text access.

Implementation in backend/reading/api.py. Confirmed interval union. Manual and confirmed speech input. Regression evidence in tests/test_reading.py. Self-reported time.

## M11 — ADAPTIVE QUIZ ENGINE

- Inputs — Completed units, settings, genre, evidence and responses.
- Expected output — Questions, scores where valid, feedback and history.
- Dependencies — M05, progress, M07 and optionally M08.
- Failure behavior — Skip unsupported questions and flag uncertain rubric judgments.
- Authority and security — Python scores validated objective keys. Restrict questions to permitted passages.

Fixed tests may interrupt reading or miss learning needs. Offer adaptive, optional checkpoint questions.

Implementation in backend/quiz.py. Checkpoint and adaptive form. Deterministic item selection. Regression evidence in tests/test_quiz.py. English word restoration.

## M12 — COMPREHENSION AND KNOWLEDGE GAP ENGINE

- Inputs — Answers, independent explanations, prerequisites and evidence.
- Expected output — Qualified gap findings, correction and reassessment.
- Dependencies — M11 history and M07 retrieval.
- Failure behavior — Mark insufficient evidence instead of inferring mastery.
- Authority and security — Python binds findings to private evidence. AI proposes interpretations.

Recognition can conceal weak understanding. Identify and remediate evidenced conceptual gaps.

Implementation in backend/learning.py. Evidence-linked gaps and reassessment. Rule-based summary. Regression evidence in tests/test_learning.py. Sparse observations.

## M13 — SPOILER-SAFE FICTION ENGINE

- Inputs — Authorized position, edition, events and query.
- Expected output — Bounded timeline, relationships, recap or safe deferral.
- Dependencies — M05, progress and M07.
- Failure behavior — Defer future-sensitive requests when the boundary is uncertain.
- Authority and security — Python restricts retrieval and screens output including graph links.

Future events can leak through tutoring. Limit fiction assistance to revealed narrative evidence.

Implementation in backend/learning.py. Continuous fiction prefix. Lexical narrative matching. Regression evidence in tests/test_learning.py and tests/test_tutor.py. Narrow narrative grammar.

## M14 — PERSONALIZED MEMORY DIGITAL TWIN

- Inputs — Dated recall outcomes, concept ID and remaining time.
- Expected output — Review queue, estimated retention and uncertainty.
- Dependencies — M11, M12 and M02.
- Failure behavior — Start uncalibrated when history is absent.
- Authority and security — Python runs approved scheduling on private histories. Separate recall from understanding and use.

Recall varies by concept and time. Estimate uncertain recall and prioritize spaced review.

Implementation in backend/memory.py. FSRS replay and due dates. FSRS scheduler. Regression evidence in tests/test_memory.py. No longitudinal calibration.

## M15 — INTELLIGENT RESUME AND RECOVERY

- Inputs — Activity dates, journey state, position and time.
- Expected output — Encouragement, bounded recap, optional check and revised plan.
- Dependencies — M02, M03, M07, M08, M11 and M13 where applicable.
- Failure behavior — Offer a position-only restart if text is absent.
- Authority and security — Python checks state before prompting. Use only authorized history.

Returning after a gap can be difficult. Help readers resume voluntarily with relevant context.

Implementation in backend/recovery.py. Seven-day voluntary return. Rules and browser-local speech. Regression evidence in tests/test_recovery.py. Local audio voice required.

## M16 — PERSONAL KNOWLEDGE GRAPH

- Inputs — Allowed passages, entities and concept evidence.
- Expected output — Searchable graph with provenance and personal learning states.
- Dependencies — M07, M12, M13 and M14.
- Failure behavior — Keep ambiguous nodes separate and omit unsupported edges.
- Authority and security — Python checks both endpoints for access. AI proposes relationships.

Related knowledge remains isolated across books. Connect sourced concepts and distinguish narrative relationships.

Implementation in backend/graph.py. Typed verified edges. NetworkX and rule-based extraction. Regression evidence in tests/test_graph.py. Limited lexical coverage.

## M17 — KNOWLEDGE-TO-ACTION ENGINE

- Inputs — Genre, supported concept, goal and response.
- Expected output — Exercise, reflection or scenario and feedback.
- Dependencies — M05, M07 and M12.
- Failure behavior — Request context or omit unsupported tasks.
- Authority and security — Python limits personal goal disclosure and validates sources. AI drafts activities.

Readers may struggle to apply ideas. Connect learning to relevant practice and goals.

Implementation in backend/practice.py. Scenario and coding practice. Template-based activities. Regression evidence in tests/test_practice.py. Code never executed.

## M18 — FINAL ASSESSMENT AND TEACH-BACK

- Inputs — Completion, genre, consent, written or oral explanation and evidence.
- Expected output — Follow-ups, completion and gap report with revision suggestions.
- Dependencies — M08, M11, M12, M14 and M17.
- Failure behavior — Report unassessed areas when declined or uncertain.
- Authority and security — Python records completion independently and protects assessment history.

Finishing pages can mask learning gaps. Offer final teach-back and separate completion from understanding.

Implementation in backend/practice.py. Optional teach-back and final report. Local MiniLM question ranking. Regression evidence in tests/test_practice.py. Manual oral transcript.

## M19 — PROGRESS AND MOTIVATION DASHBOARD

- Inputs — Authenticated library, plans, sessions, reviews and assessments.
- Expected output — Progress views, reports, encouragement, graph links and exports.
- Dependencies — M02, M03, M09, M11, M14, M16 and M18.
- Failure behavior — Show empty or unavailable states for missing records.
- Authority and security — Python scopes aggregates and exports to the owner. AI may phrase encouragement.

Readers lack a unified view of progress. Present private reading and learning records across journeys.

Implementation in backend/dashboard.py. Owner dashboard export. SQL and local metrics. Regression evidence in tests/test_dashboard.py. One library page.

## M20 — AUTONOMOUS ORCHESTRATOR AND VALIDATOR

- Inputs — Authenticated intent, evidence, workflow state, limits and usage.
- Expected output — Validated decision, controlled call or denial and audit record.
- Dependencies — All participating modules and earlier authorization and budget controls.
- Failure behavior — Stop unsafe actions and recover from confirmed state with bounded retries.
- Authority and security — Python gates every action by authorization, evidence, position and budget. Redact logs.

Agent actions can incur costs or corrupt state. Coordinate validated workflows, provider use and recovery.

Implementation in backend/gateway.py. Action validation, replay and budgets. Policy routing with gated provider transports. Regression evidence in tests/test_gateway.py and tests/test_insights.py. Process-local provider health.
