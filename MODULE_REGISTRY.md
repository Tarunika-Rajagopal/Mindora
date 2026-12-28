# BIBLION — Module registry

**Stage 0 · Specification only · Stage 1 remains locked.** All later stages require explicit project-owner approval in order. No paid calls in Stage 0. The proposed development cap is 650 credits with a protected 450-credit reserve.

Python controls authorization, calculations and state transitions. LLM outputs are proposals subject to validation. Metadata never grants full-text access. Use only authorized, owner-scoped evidence within the permitted reading position.

[Scope](PROJECT_SCOPE.md) · [Requirements](REQUIREMENTS.md) · [Registry](MODULE_REGISTRY.md) · [Acceptance](ACCEPTANCE_CRITERIA.md)

Each entry specifies planned behavior. Stages indicate delivery and later integration. Dependencies describe capabilities, with no permission to advance another stage. Shared controls apply before any use, including before M20 consolidates them.

## M01 — BOOK MOTIVATION ENGINE

**NOT_STARTED** · Stages 5

Readers may lack a reason to start. Explain the chosen book's potential value and encourage completion.

- Inputs — Book identifiers, description or concept and optional goals.
- Expected output — Personal benefit statement and original encouragement.
- Dependencies — User selection, M04 when available.
- Failure behavior — With only a title, qualify uncertainty and request details for specific claims.
- Planned technology — Sarvam 105B, optional Bulbul.
- Authority and security — Python preserves selection. Label generated quotes as original and limit external context.
- Acceptance — Without a profile, keep the same title and avoid attributed inventions or promises.

Problem:

Readers may want to read a particular book but lack motivation or understanding of its potential learning benefits.

Required functionality:

- Accept a user-selected book.
- Accept book title, author, ISBN, description or concept.
- Explain potential learning outcomes.
- Explain why the book may be valuable.
- Generate personalized motivational messages.
- Provide original motivational quotations.
- Generate optional spoken motivation using Sarvam TTS.
- Encourage continued progress and book completion.

Restrictions:

- Do not replace the user's chosen book with another recommendation.
- Do not require previous knowledge profiling before motivation can be provided.
- Do not fabricate author quotations.
- Do not guarantee personal, academic or professional outcomes.

## M02 — ADAPTIVE READING PLANNER

**NOT_STARTED** · Stages 6

Deadlines can exceed reading capacity. Plan feasible reading and revision across available days.

- Inputs — Extent, completed units, deadline or duration, minutes and observed pace.
- Expected output — Daily targets, reserves and feasibility explanation.
- Dependencies — Journey extent and time preferences, later session records.
- Failure behavior — Flag missing pace assumptions or invalid dates and offer revised constraints.
- Planned technology — Python, optional OR-Tools.
- Authority and security — Python calculates every target from owner-scoped records.
- Acceptance — After a missed day, remaining allocations cover outstanding units within capacity or explicitly report infeasibility.

Required functionality:

- Accept total pages or supported reading locations.
- Accept target completion date or duration.
- Accept available daily reading time.
- Estimate feasible reading targets.
- Track observed reading speed.
- Reserve reasonable assessment and revision time.
- Reschedule missed reading sessions.
- Identify unrealistic completion targets.
- Provide alternative feasible plans.

Python must be the authority for schedule calculations.

## M03 — MULTI-BOOK JOURNEY MANAGER

**NOT_STARTED** · Stages 6

Separate plans can double-book time. Coordinate independent journeys within one budget.

- Inputs — Book IDs, states, priorities, deadlines and daily minutes.
- Expected output — Per-book shares and lifecycle states.
- Dependencies — M02, user library.
- Failure behavior — Expose conflicts and request reprioritization without erasing progress.
- Planned technology — Python, PostgreSQL.
- Authority and security — Python enforces ownership and aggregate limits.
- Acceptance — Pause one of two books and redistribute only available time while retaining both histories.

Required functionality:

- Support multiple active books simultaneously.
- Maintain separate journeys for each book.
- Manage individual deadlines and preferences.
- Allocate a shared daily time budget.
- Preserve individual reading progress.
- Support pause, resume, completion and discontinuation.
- Prevent time-budget conflicts.
- Support user-defined book priorities.

Combined allocations must respect the user's available reading time.

## M04 — HYBRID BOOK INGESTION

**NOT_STARTED** · Stages 3,4

Book identity and usable text can diverge. Identify editions and acquire authorized, traceable material.

- Inputs — Search terms, manual metadata, files or photographs and permission.
- Expected output — Edition candidates or a manual metadata record (Stage 3) and, when authorized content is supplied, linked structured text (Stage 4) with page or chapter references.
- Dependencies — Metadata sources, permission and private storage.
- Failure behavior — Quarantine invalid files and offer correction for uncertain extraction.
- Planned technology — Python, PyMuPDF, EbookLib, PaddleOCR, OpenCV, Pillow, selective Parse.
- Authority and security — Python checks files and permissions before extraction. Treat text as untrusted.
- Acceptance — A metadata search grants no text access and a corrected scan retains its source and edition.

Required functionality:

- Book search by title, author or ISBN.
- PDF ingestion.
- EPUB ingestion.
- Manual book entry. FR-M04-003 covers fallback metadata creation without a lookup match or file in Stage 3 and ingestion of authorized documents against the same record in Stage 4.
- Physical-page photograph ingestion.
- OCR-based extraction.
- Page and chapter identification.
- Edition identification.
- Structured document storage.
- Source provenance.

Preferred extraction strategy:

1. Local text extraction.
2. Local OCR when necessary.
3. Selective Sarvam Document AI Parse for difficult documents.
4. Extraction validation and user correction where necessary.

Never assume that book metadata provides full-text access.

## M05 — GENRE INTELLIGENCE ENGINE

**NOT_STARTED** · Stages 5

Different genres call for different learning styles. Adapt explanations, intensity and assessment to genre.

- Inputs — Genre choice, metadata and intensity.
- Expected output — Overridable learning policy.
- Dependencies — M04 metadata or manual choice.
- Failure behavior — Ask for selection when classification is ambiguous.
- Planned technology — Python, optional Sarvam 105B.
- Authority and security — Python honors owner override over model suggestions.
- Acceptance — Changing fiction to technical changes question and recap style and persists over suggestions.

Support genre-specific learning policies for:

- Fiction.
- Fantasy.
- Science fiction.
- Technical and programming books.
- Academic books.
- Science books.
- Self-improvement.
- History.
- Biography.
- Other supported categories.

Required functionality:

- User-defined genre selection.
- Optional AI-assisted genre classification.
- Genre override.
- Appropriate assessment style.
- Genre-specific explanations.
- Genre-specific graph generation and recaps.
- Appropriate learning intensity.

Fiction and technical books must not be forced into identical learning workflows.

## M06 — DIGITAL READING WORKSPACE

**NOT_STARTED** · Stages 7,8,9,10

Digital readers lose position and context. Provide responsive reading with persistent navigation and learning tools.

- Inputs — Authorized PDF or EPUB, position, selection and session.
- Expected output — Rendered book, saved location, annotations and assistance.
- Dependencies — M04, M09 for annotations, M07 and M08 for assistance.
- Failure behavior — Keep last confirmed position on render or sync failure.
- Planned technology — PDF.js, epub.js, React PWA.
- Authority and security — Python validates book access and saved locations. Isolate document content.
- Acceptance — Reopening after resizing restores the same PDF page or EPUB passage on mobile and desktop.

Required functionality:

- Built-in PDF reader.
- Built-in EPUB reader.
- Responsive desktop and mobile interface.
- Page navigation.
- Reading position persistence.
- Bookmarks.
- Highlights.
- Reading session tracking.
- Progress visualization.
- Selected-text explanation.
- Optional read-aloud functionality.

Distinguish fixed PDF page numbers from reflowable EPUB reading locations.

## M07 — AI TEXT LEARNING ASSISTANT

**NOT_STARTED** · Stages 9

Readers need reliable passage clarification. Answer multilingual questions from authorized evidence.

- Inputs — Question, selection, language and permitted passages.
- Expected output — Cited explanation or explicit evidence gap.
- Dependencies — M04, current reading boundary and retrieval.
- Failure behavior — Withhold unsupported claims and request an excerpt.
- Planned technology — Sarvam 105B, Sentence Transformers, Qdrant and BM25.
- Authority and security — Python filters by user, edition and position before retrieval and validates references.
- Acceptance — A cited answer resolves to allowed text and an absent passage produces no invented answer.

Required functionality:

- Contextual doubt clarification.
- Source-grounded book explanations.
- Selected-passage explanations.
- Simplified explanations.
- Real-life examples.
- Multilingual explanations.
- Source citations.
- Book-specific context.
- Insufficient-evidence handling.

The assistant must not invent unavailable book content.

## M08 — AI VOICE LEARNING ASSISTANT

**NOT_STARTED** · Stages 10,11

Speech and mixed-language study need accessible alternatives. Support spoken tutoring, capture and responses.

- Inputs — Permitted audio, language, book and intended action.
- Expected output — Transcript, validated spoken or text reply and proposed update.
- Dependencies — M07, progress and notes controls, M11 for oral assessment.
- Failure behavior — Offer editable text when speech fails or permission is denied.
- Planned technology — Saaras v4, Sarvam 105B with RAG, validation, Bulbul v4 Flash.
- Authority and security — Python checks consent and validates state changes. Confirm ambiguous transcripts.
- Acceptance — Exercise Tamil, English and code-switching and verify that an incorrect transcript can be corrected before a write.

Required functionality:

- Voice-based questions.
- Speech-to-Text.
- Text-to-Speech.
- Conversational learning.
- Spoken explanations.
- Voice notes.
- Voice-based assessment responses.
- Voice-based reading progress updates.
- Tamil, English and mixed-language interaction.
- Text fallback when voice services are unavailable.

Preferred provider pipeline:

Saaras → Sarvam LLM with BIBLION RAG → output validation → Bulbul.

Samvaad is optional and must not become a mandatory dependency for the website's voice tutor.

## M09 — INTELLIGENT NOTES MANAGER

**NOT_STARTED** · Stages 8,10

Annotations become fragmented across books. Organize and retrieve source-linked personal annotations.

- Inputs — Text, audio, selections, locations and book ID.
- Expected output — Editable, searchable and exportable annotations.
- Dependencies — M06 or physical references, M08 for speech.
- Failure behavior — Preserve distinct entries when matches are uncertain.
- Planned technology — PostgreSQL, Sentence Transformers, Saaras.
- Authority and security — Python checks ownership for every operation. Similarity only suggests duplicates.
- Acceptance — Find a linked note, edit and export it, then delete it without altering a similar note.

Required functionality:

- Text notes.
- Voice notes.
- Highlights.
- Bookmarks.
- Book-specific organization.
- Concept categorization.
- Semantic duplicate detection.
- Searchable annotations.
- Source references.
- Edit, export and deletion controls.

## M10 — PHYSICAL READING TRACKER

**NOT_STARTED** · Stages 7,10

Offline print reading lacks synchronized records. Track physical sessions independently of text access.

- Inputs — Edition, start and end, duration, manual or spoken report.
- Expected output — Validated session and synchronized progress.
- Dependencies — M04 identity, M08 for speech.
- Failure behavior — Queue offline updates privately and flag edition conflicts.
- Planned technology — Python, PWA, PostgreSQL.
- Authority and security — Python verifies owner, range and duplicate identifiers.
- Acceptance — Replay an offline session twice and count it once without generating absent page content.

Required functionality:

- Manual reading progress updates.
- Voice-based progress updates.
- Start-page and end-page entry.
- Session duration entry.
- Physical book edition identification.
- Duplicate session detection.
- Reading progress synchronization.
- Offline reading journey support.

If the user has not supplied the relevant book content, the system may track progress but must not invent page-specific quizzes or summaries.

## M11 — ADAPTIVE QUIZ ENGINE

**NOT_STARTED** · Stages 11

Fixed tests may interrupt reading or miss learning needs. Offer adaptive, optional checkpoint questions.

- Inputs — Completed units, settings, genre, evidence and responses.
- Expected output — Questions, scores where valid, feedback and history.
- Dependencies — M05, progress, M07 and optionally M08.
- Failure behavior — Skip unsupported questions and flag uncertain rubric judgments.
- Planned technology — Python, Pydantic, Sarvam 105B.
- Authority and security — Python scores validated objective keys. Restrict questions to permitted passages.
- Acceptance — At five new pages offer a checkpoint by default. Skipping or answering incorrectly leaves progress unchanged.

Required functionality:

- Default checkpoint after every five completed pages.
- Configurable page, chapter or session checkpoints.
- Multiple-choice questions.
- Short-answer questions.
- Descriptive questions.
- Optional oral answers.
- Genre-appropriate questions.
- Corrective explanations.
- Assessment history.
- Adaptive question selection.

Objective scoring must use deterministic validated answer keys.

Descriptive answer assessment may use LLM-assisted rubrics with uncertainty handling.

Reading progress must remain independent of quiz performance.

## M12 — COMPREHENSION AND KNOWLEDGE GAP ENGINE

**NOT_STARTED** · Stages 12

Recognition can conceal weak understanding. Identify and remediate evidenced conceptual gaps.

- Inputs — Answers, independent explanations, prerequisites and evidence.
- Expected output — Qualified gap findings, correction and reassessment.
- Dependencies — M11 history and M07 retrieval.
- Failure behavior — Mark insufficient evidence instead of inferring mastery.
- Planned technology — Python, Sarvam 105B.
- Authority and security — Python binds findings to private evidence. AI proposes interpretations.
- Acceptance — Contrast a correct choice with a faulty explanation and reassess the identified gap without a fabricated percentage.

Required functionality:

- Identify missing concepts.
- Detect possible misconceptions.
- Identify prerequisite weaknesses.
- Retrieve relevant evidence.
- Provide personalized corrective explanations.
- Reassess previously misunderstood concepts.
- Track independent explanation ability.
- Distinguish recognition from actual understanding.

Do not fabricate comprehension percentages or mastery estimates.

## M13 — SPOILER-SAFE FICTION ENGINE

**NOT_STARTED** · Stages 12

Future events can leak through tutoring. Limit fiction assistance to revealed narrative evidence.

- Inputs — Authorized position, edition, events and query.
- Expected output — Bounded timeline, relationships, recap or safe deferral.
- Dependencies — M05, progress and M07.
- Failure behavior — Defer future-sensitive requests when the boundary is uncertain.
- Planned technology — Python, filtered Qdrant and BM25, Sarvam 105B.
- Authority and security — Python restricts retrieval and screens output including graph links.
- Acceptance — A planted later reveal appears in neither retrieved context nor visible output before its authorized position.

Required functionality:

- Character extraction.
- Character relationship mapping.
- Story timeline tracking.
- Previously revealed event tracking.
- Progress-bounded summaries.
- Spoiler-safe questions.
- Spoiler-aware retrieval and output validation.

Restrict source retrieval to authorized reading positions.

Maintain appropriate handling for questions that might reveal future events.

Do not claim universal zero-spoiler guarantees.

## M14 — PERSONALIZED MEMORY DIGITAL TWIN

**NOT_STARTED** · Stages 13

Recall varies by concept and time. Estimate uncertain recall and prioritize spaced review.

- Inputs — Dated recall outcomes, concept ID and remaining time.
- Expected output — Review queue, estimated retention and uncertainty.
- Dependencies — M11, M12 and M02.
- Failure behavior — Start uncalibrated when history is absent.
- Planned technology — Python, Py-FSRS.
- Authority and security — Python runs approved scheduling on private histories. Separate recall from understanding and use.
- Acceptance — Replay identical dated reviews with fixed settings and reproduce due dates while respecting review minutes.

Required functionality:

- Concept-specific recall history.
- Estimated memory retention.
- Spaced repetition scheduling.
- Concept-specific revision priority.
- Assessment-driven memory updates.
- Time-budget-aware review.
- Cold-start handling.
- Uncertainty handling.

Use Py-FSRS or another explicitly approved validated scheduling approach.

Distinguish recall, understanding and practical application.

Do not present the digital twin as a medically or scientifically exact representation of the human brain.

## M15 — INTELLIGENT RESUME AND RECOVERY

**NOT_STARTED** · Stages 15

Returning after a gap can be difficult. Help readers resume voluntarily with relevant context.

- Inputs — Activity dates, journey state, position and time.
- Expected output — Encouragement, bounded recap, optional check and revised plan.
- Dependencies — M02, M03, M07, M08, M11 and M13 where applicable.
- Failure behavior — Offer a position-only restart if text is absent.
- Planned technology — Python rules, Sarvam 105B, Bulbul.
- Authority and security — Python checks state before prompting. Use only authorized history.
- Acceptance — An inactive active book receives a suggestion while paused and abandoned books receive none.

Required functionality:

- Detect reading inactivity using reliable initial rules.
- Provide non-punitive encouragement.
- Generate progress-specific recaps.
- Conduct optional recall checks.
- Identify forgotten concepts.
- Generate audio recaps.
- Recalculate remaining reading schedules.
- Respect voluntary pause or abandonment decisions.

Predictive abandonment ML requires sufficient real behavioral data and proper validation.

## M16 — PERSONAL KNOWLEDGE GRAPH

**NOT_STARTED** · Stages 14

Related knowledge remains isolated across books. Connect sourced concepts and distinguish narrative relationships.

- Inputs — Allowed passages, entities and concept evidence.
- Expected output — Searchable graph with provenance and personal learning states.
- Dependencies — M07, M12, M13 and M14.
- Failure behavior — Keep ambiguous nodes separate and omit unsupported edges.
- Planned technology — NetworkX, React Flow, Sentence Transformers.
- Authority and security — Python checks both endpoints for access. AI proposes relationships.
- Acceptance — Trace a cross-book edge to both sources and keep fiction relationships separately identifiable.

Required functionality:

- Concept extraction.
- Entity relationships.
- Prerequisite relationships.
- Cross-book connections.
- Semantic duplicate identification.
- Source provenance.
- Personal concept mastery states.
- Graph visualization.
- Searchable personal knowledge.

Keep fiction character graphs and conceptual knowledge graphs appropriately differentiated.

## M17 — KNOWLEDGE-TO-ACTION ENGINE

**NOT_STARTED** · Stages 16

Readers may struggle to apply ideas. Connect learning to relevant practice and goals.

- Inputs — Genre, supported concept, goal and response.
- Expected output — Exercise, reflection or scenario and feedback.
- Dependencies — M05, M07 and M12.
- Failure behavior — Request context or omit unsupported tasks.
- Planned technology — Python, Sarvam 105B.
- Authority and security — Python limits personal goal disclosure and validates sources. AI drafts activities.
- Acceptance — A programming goal yields relevant practice and a recreational journey can use reflection.

Required functionality:

- Practical learning activities.
- Technical coding exercises when appropriate.
- Real-life scenarios.
- Reflection questions.
- Application-focused assessments.
- Personal goal connections.
- Feedback on practical decisions.

Activities must be relevant to the selected genre and user objectives.

## M18 — FINAL ASSESSMENT AND TEACH-BACK

**NOT_STARTED** · Stages 16

Finishing pages can mask learning gaps. Offer final teach-back and separate completion from understanding.

- Inputs — Completion, genre, consent, written or oral explanation and evidence.
- Expected output — Follow-ups, completion and gap report with revision suggestions.
- Dependencies — M08, M11, M12, M14 and M17.
- Failure behavior — Report unassessed areas when declined or uncertain.
- Planned technology — Python, Sarvam 105B, Saaras.
- Authority and security — Python records completion independently and protects assessment history.
- Acceptance — Declining retains completion and an accepted teach-back distinguishes recall from application.

Required functionality:

- Optional genre-appropriate final assessment.
- Written explanations.
- Oral explanations.
- AI follow-up questioning.
- Concept recall evaluation.
- Practical understanding evaluation.
- Knowledge gap report.
- Post-completion revision suggestions.
- Completion report.

Completing every page does not necessarily mean mastering every concept.

## M19 — PROGRESS AND MOTIVATION DASHBOARD

**NOT_STARTED** · Stages 17

Readers lack a unified view of progress. Present private reading and learning records across journeys.

- Inputs — Authenticated library, plans, sessions, reviews and assessments.
- Expected output — Progress views, reports, encouragement, graph links and exports.
- Dependencies — M02, M03, M09, M11, M14, M16 and M18.
- Failure behavior — Show empty or unavailable states for missing records.
- Planned technology — Next.js, React, Recharts, PostgreSQL.
- Authority and security — Python scopes aggregates and exports to the owner. AI may phrase encouragement.
- Acceptance — Reconcile displayed totals and exports to stored sessions and show no synthetic history for a new account.

Required functionality:

- Personal reading library.
- Multiple active book journeys.
- Per-book progress bars.
- Planned and completed sessions.
- Reading time.
- Assessment history.
- Revision status.
- Knowledge graph access.
- Learning reports.
- Personalized encouragement.
- Data exports.

All displayed production values must originate from genuine stored records.

## M20 — AUTONOMOUS ORCHESTRATOR AND VALIDATOR

**NOT_STARTED** · Stages 18

Agent actions can incur costs or corrupt state. Coordinate validated workflows, provider use and recovery.

- Inputs — Authenticated intent, evidence, workflow state, limits and usage.
- Expected output — Validated decision, controlled call or denial and audit record.
- Dependencies — All participating modules and earlier authorization and budget controls.
- Failure behavior — Stop unsafe actions and recover from confirmed state with bounded retries.
- Planned technology — FastAPI, Python, LangGraph, Pydantic.
- Authority and security — Python gates every action by authorization, evidence, position and budget. Redact logs.
- Acceptance — Reject unauthorized model proposals and concurrent overspend and replay an interrupted write only once.

Required functionality:

- Workflow routing.
- Controlled AI-agent coordination.
- Deterministic decision enforcement.
- API gateway.
- Usage ledger.
- Credit-budget protection.
- Retry and timeout management.
- API health monitoring.
- Error handling.
- Safe workflow recovery.
- Access-control validation.
- Source-grounding validation.
- Reading-position validation.
- Audit records.

LLM-generated actions must not directly modify authoritative application state without appropriate validation.
