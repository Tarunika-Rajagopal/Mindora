# BIBLION — Requirements

**Stage 0 · Specification only · Stage 1 remains locked.** All later stages require explicit project-owner approval in order. No paid calls in Stage 0. The proposed development cap is 650 credits with a protected 450-credit reserve.

Python controls authorization, calculations and state transitions. LLM outputs are proposals subject to validation. Metadata never grants full-text access. Use only authorized, owner-scoped evidence within the permitted reading position.

[Scope](PROJECT_SCOPE.md) · [Requirements](REQUIREMENTS.md) · [Registry](MODULE_REGISTRY.md) · [Acceptance](ACCEPTANCE_CRITERIA.md)

## Interpretation and traceability

MUST is mandatory. SHOULD is expected unless justified. COULD is an optional feature. User participation in assessment, speech and reminders is always voluntary. Conditional requirements apply when the associated path is selected and supported. M18 evaluation behavior applies if the optional assessment is chosen. Completion reporting remains independent.

Each FR inherits the module identified in its ID, the inputs, expected output, dependencies and failure behavior immediately above its table, and the restrictions in the matching [registry entry](MODULE_REGISTRY.md). Use the subset relevant to the stated action. A row passes when every listed behavior and its observation hold on valid input and invalid input follows the safe failure contract. All stages refer to the [locked roadmap](PROJECT_SCOPE.md).

| Module | Inclusive requirement range | Delivery stages |
|---|---|---|
| M01 — BOOK MOTIVATION ENGINE | FR-M01-001 through FR-M01-006 | 5 |
| M02 — ADAPTIVE READING PLANNER | FR-M02-001 through FR-M02-003 | 6 |
| M03 — MULTI-BOOK JOURNEY MANAGER | FR-M03-001 through FR-M03-004 | 6 |
| M04 — HYBRID BOOK INGESTION | FR-M04-001 through FR-M04-005 | 3,4 |
| M05 — GENRE INTELLIGENCE ENGINE | FR-M05-001 through FR-M05-005 | 5 |
| M06 — DIGITAL READING WORKSPACE | FR-M06-001 through FR-M06-006 | 7,8,9,10 |
| M07 — AI TEXT LEARNING ASSISTANT | FR-M07-001 through FR-M07-004 | 9 |
| M08 — AI VOICE LEARNING ASSISTANT | FR-M08-001 through FR-M08-005 | 10,11 |
| M09 — INTELLIGENT NOTES MANAGER | FR-M09-001 through FR-M09-005 | 8,10 |
| M10 — PHYSICAL READING TRACKER | FR-M10-001 through FR-M10-004 | 7,10 |
| M11 — ADAPTIVE QUIZ ENGINE | FR-M11-001 through FR-M11-004 | 11 |
| M12 — COMPREHENSION AND KNOWLEDGE GAP ENGINE | FR-M12-001 through FR-M12-003 | 12 |
| M13 — SPOILER-SAFE FICTION ENGINE | FR-M13-001 through FR-M13-002 | 12 |
| M14 — PERSONALIZED MEMORY DIGITAL TWIN | FR-M14-001 through FR-M14-003 | 13 |
| M15 — INTELLIGENT RESUME AND RECOVERY | FR-M15-001 through FR-M15-004 | 15 |
| M16 — PERSONAL KNOWLEDGE GRAPH | FR-M16-001 through FR-M16-003 | 14 |
| M17 — KNOWLEDGE-TO-ACTION ENGINE | FR-M17-001 through FR-M17-002 | 16 |
| M18 — FINAL ASSESSMENT AND TEACH-BACK | FR-M18-001 through FR-M18-003 | 16 |
| M19 — PROGRESS AND MOTIVATION DASHBOARD | FR-M19-001 through FR-M19-003 | 17 |
| M20 — AUTONOMOUS ORCHESTRATOR AND VALIDATOR | FR-M20-001 through FR-M20-004 | 18 |

## Workflow and reading modes

Document the following end-to-end workflow:

1. User registers or logs in.
2. User opens their personal reading dashboard.
3. User adds a book using title, ISBN, uploaded file or manual details.
4. System identifies available metadata and authorized content.
5. User selects genre and reading mode.
6. Motivation engine explains potential learning benefits.
7. User specifies reading deadline, available daily time and preferences.
8. Python generates a feasible reading plan.
9. User begins digital or physical reading.
10. User accesses text or voice assistance while reading.
11. User creates notes, highlights and bookmarks.
12. User completes a reading checkpoint.
13. System conducts an appropriate optional assessment.
14. System updates comprehension and recall records.
15. System updates knowledge relationships where sufficient evidence exists.
16. Reading progress is saved.
17. The planner recalculates future activities when necessary.
18. Multiple active books share the user's available time budget.
19. Inactive journeys can trigger recovery suggestions.
20. Book completion triggers appropriate final assessment or reflection.
21. The dashboard presents real reading and learning records.
22. Future revision is scheduled when appropriate.

Support digital, physical and hybrid reading journeys.

Do not require every recreational reader to complete compulsory academic examinations.

- Digital — preserve PDF page identity and EPUB book-relative anchors across reflow. Use chapter or session triggers where no pages exist.
- Physical — capture manual or confirmed spoken ranges and duration, including offline entries. Page reports alone authorize no page-level generation.
- Hybrid — join only verified equivalent edition locations. Preserve unmatched progress separately until confirmed. Count shared coverage once and never infer that skipped material was read.

## Genre policies

User choice overrides suggestions. Apply the selected intensity to explanations, checkpoint frequency when configured, recaps and graph detail. Keep future narrative facts outside every output.

| Genre | Explanation and recap | Question and graph emphasis |
|---|---|---|
| Fiction | Revealed scenes and motives | Optional interpretation, character ties |
| Fantasy | Revealed world rules | Light recall, factions and characters |
| Science fiction | Established premises | Inference, event and technology links |
| Technical and programming | Worked procedures | Practice, concept prerequisites |
| Academic | Arguments and evidence | Teach-back, claim dependencies |
| Science | Mechanisms and observations | Predictions, supported causal links |
| Self-improvement | Habits and goals | Reflection, action links |
| History | Chronology and context | Compare evidence, dated event links |
| Biography | Documented life stages | Reflect on decisions, people and events |
| Other supported categories | Reader-selected focus | Light prompts, evidenced entities only |

## Acquisition and evidence

Define explicit distinctions between:

### A. Metadata

Potential sources:

- Google Books API.
- Open Library API.
- User-supplied details.
- ISBN-based identification.

Metadata may include title, author, description, cover, edition and available page count.

### B. Full or Partial Book Content

Permitted sources:

- User-authorized PDF uploads.
- User-authorized EPUB uploads.
- User-supplied physical-page photographs.
- User-provided notes.
- Appropriately licensed book content.
- Eligible public-domain works.
- Authorized excerpts and previews.

Do not rely on pirated sources.

Do not bypass DRM or access controls.

### C. Content Availability States

Define and document at minimum:

- Metadata available only.
- Partial content available.
- Full authorized content available.
- User notes available.
- Extraction failed.
- Content unavailable.
- Edition or page mapping unverified.

AI capabilities must adapt to the available source evidence.

A book title and page number must never be treated as verified access to the page contents.

| Evidence state | Permitted behavior |
|---|---|
| Metadata only | Identify, motivate from known description and plan with confirmed extent. No page claims. |
| Partial | Cite only verified authorized spans. Ask for missing portions. |
| Full authorized | Ground within the permitted position and edition even when later text exists. |
| User notes | Attribute to the reader and never promote notes to verified book text. |
| Extraction failed | Exclude failed spans and offer correction or reprocessing. |
| Unavailable | Allow manual tracking and request evidence for content tasks. |
| Mapping unverified | Avoid page claims, cross-edition joins and uncertain spoiler boundaries. |

States may coexist. Apply the most restrictive relevant rule per span. Preserve source, permission, edition, extraction method and locator through indexing and citation. Prefer local extraction, then local OCR, then selectively approved Parse, followed by validation and correction. Recheck access on retrieval, export and cache hits.

## Decision authority

Freeze a clear authority boundary.

### Python authority

Python must control:

- Reading progress calculations.
- Remaining pages.
- Reading deadlines.
- Daily time allocation.
- Multi-book scheduling.
- Session validation.
- Objective assessment scores.
- Approved memory scheduling calculations.
- Budget enforcement.
- Database state transitions.
- User authorization.
- Workflow routing where deterministic.
- Duplicate detection using defined identifiers.
- Numerical consistency validation.

### LLM responsibility

The LLM may handle:

- Natural language interpretation.
- Motivation generation.
- Explanations.
- Concept extraction.
- Question generation.
- Source-based summarization.
- Assisted descriptive answer assessment.
- Relationship extraction.
- Scenario generation.
- Personalized educational feedback.

LLM outputs must be treated as proposals or generated content until appropriately validated.

The LLM must not invent authoritative scores, silently change schedules or bypass access rules.

Objective keys require independent validation before deterministic scoring. Descriptive rubrics may use model assistance with uncertainty. Memory scheduling uses Py-FSRS unless an alternative is explicitly approved and validated. Inactivity uses rules until adequate real data and validation support prediction. The [cost policy](PROJECT_SCOPE.md) binds all provider calls.

## Functional contracts

## M01 — BOOK MOTIVATION ENGINE

- Inputs — Book identifiers, description or concept and optional goals.
- Expected output — Personal benefit statement and original encouragement.
- Dependencies — User selection, M04 when available.
- Failure behavior — With only a title, qualify uncertainty and request details for specific claims.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M01-001 | MUST | 5 | Accept a user-selected book. Accept book title, author, ISBN, description or concept. | A concept or ISBN can start the flow without prior profiling. |
| FR-M01-002 | MUST | 5 | Explain potential learning outcomes. Explain why the book may be valuable. Generate personalized motivational messages. | Benefits are conditional and tailored to the supplied goal. |
| FR-M01-003 | MUST | 5 | Provide original motivational quotations. | Generated lines carry no false attribution. |
| FR-M01-004 | COULD | 5 | Generate optional spoken motivation using Sarvam TTS. | Opting out produces no speech call. |
| FR-M01-005 | MUST | 5 | Encourage continued progress and book completion. | Encouragement refers to the selected book. |
| FR-M01-006 | MUST | 5 | Do not replace the user's chosen book with another recommendation. Do not require previous knowledge profiling before motivation can be provided. Do not fabricate author quotations. Do not guarantee personal, academic or professional outcomes. | Try a new user with a chosen title and no history. |

## M02 — ADAPTIVE READING PLANNER

- Inputs — Extent, completed units, deadline or duration, minutes and observed pace.
- Expected output — Daily targets, reserves and feasibility explanation.
- Dependencies — Journey extent and time preferences, later session records.
- Failure behavior — Flag missing pace assumptions or invalid dates and offer revised constraints.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M02-001 | MUST | 6 | Accept total pages or supported reading locations. Accept target completion date or duration. Accept available daily reading time. | Reject missing extent, invalid dates and negative minutes. |
| FR-M02-002 | MUST | 6 | Estimate feasible reading targets. Track observed reading speed. Reserve reasonable assessment and revision time. | Show the pace basis and separate reading, assessment and revision minutes. |
| FR-M02-003 | MUST | 6 | Reschedule missed reading sessions. Identify unrealistic completion targets. Provide alternative feasible plans. | Recompute after a missed day and expose an infeasible target with an alternative. |

## M03 — MULTI-BOOK JOURNEY MANAGER

- Inputs — Book IDs, states, priorities, deadlines and daily minutes.
- Expected output — Per-book shares and lifecycle states.
- Dependencies — M02, user library.
- Failure behavior — Expose conflicts and request reprioritization without erasing progress.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M03-001 | MUST | 6 | Support multiple active books simultaneously. Maintain separate journeys for each book. Manage individual deadlines and preferences. | Two concurrent journeys keep separate deadlines and preferences. |
| FR-M03-002 | MUST | 6 | Allocate a shared daily time budget. | Summed daily minutes stay within capacity. |
| FR-M03-003 | MUST | 6 | Preserve individual reading progress. Support pause, resume, completion and discontinuation. | Switch states and verify each saved position. |
| FR-M03-004 | MUST | 6 | Prevent time-budget conflicts. Support user-defined book priorities. | Conflicting priorities produce a feasible split or a visible conflict. |

## M04 — HYBRID BOOK INGESTION

- Inputs — Search terms, manual metadata, files or photographs and permission.
- Expected output — Edition candidates or a manual metadata record (Stage 3) and, when authorized content is supplied, linked structured text (Stage 4) with page or chapter references.
- Dependencies — Metadata sources, permission and private storage.
- Failure behavior — Quarantine invalid files and offer correction for uncertain extraction.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M04-001 | MUST | 3 | Book search by title, author or ISBN. | Title, author and ISBN searches return identifiable candidates. |
| FR-M04-002 | MUST | 4 | PDF ingestion. EPUB ingestion. | Each supported file yields referenced units or an explicit extraction error. |
| FR-M04-003 | MUST | 3,4 | Stage 3 supports manual book metadata creation as a fallback. Stage 4 integrates the saved record with document ingestion. | Stage 3 saves the record without a lookup match or file. Stage 4 links an authorized document to that same record without creating a duplicate. |
| FR-M04-004 | MUST | 4 | Physical-page photograph ingestion. OCR-based extraction. | A photo yields reviewable text or a correction request. |
| FR-M04-005 | MUST | 3,4 | Page and chapter identification. Edition identification. Structured document storage. Source provenance. | Persist a sample chapter with edition, source and location. |

## M05 — GENRE INTELLIGENCE ENGINE

- Inputs — Genre choice, metadata and intensity.
- Expected output — Overridable learning policy.
- Dependencies — M04 metadata or manual choice.
- Failure behavior — Ask for selection when classification is ambiguous.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M05-001 | MUST | 5 | Support genre policies for these categories. Fiction. Fantasy. Science fiction. Technical and programming books. Academic books. Science books. Self-improvement. History. Biography. Other supported categories. | Each listed category selects a policy from the genre table. |
| FR-M05-002 | MUST | 5 | User-defined genre selection. | Manual choice works without classification. |
| FR-M05-003 | COULD | 5 | Optional AI-assisted genre classification. | Display a suggestion that the reader can reject. |
| FR-M05-004 | MUST | 5 | Genre override. | A later override supersedes classification. |
| FR-M05-005 | MUST | 5 | Appropriate assessment style. Genre-specific explanations. Genre-specific graph generation and recaps. Appropriate learning intensity. | Compare question, explanation, graph, recap and intensity across genres. |

## M06 — DIGITAL READING WORKSPACE

- Inputs — Authorized PDF or EPUB, position, selection and session.
- Expected output — Rendered book, saved location, annotations and assistance.
- Dependencies — M04, M09 for annotations, M07 and M08 for assistance.
- Failure behavior — Keep last confirmed position on render or sync failure.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M06-001 | MUST | 7 | Built-in PDF reader. Built-in EPUB reader. Responsive desktop and mobile interface. Page navigation. | Open both formats and navigate on desktop and mobile. |
| FR-M06-002 | MUST | 7 | Reading position persistence. | Reopen the saved position after closing. |
| FR-M06-003 | MUST | 8 | Bookmarks. Highlights. | Restore saved marks at the selected text. |
| FR-M06-004 | MUST | 7,8 | Reading session tracking. Progress visualization. | A completed session updates visible progress once. |
| FR-M06-005 | MUST | 9 | Selected-text explanation. | Explanation cites the selection. |
| FR-M06-006 | COULD | 10 | Optional read-aloud functionality. | Read-aloud runs only on request. |

## M07 — AI TEXT LEARNING ASSISTANT

- Inputs — Question, selection, language and permitted passages.
- Expected output — Cited explanation or explicit evidence gap.
- Dependencies — M04, current reading boundary and retrieval.
- Failure behavior — Withhold unsupported claims and request an excerpt.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M07-001 | MUST | 9 | Contextual doubt clarification. Source-grounded book explanations. Selected-passage explanations. | Resolve a selected passage using only its authorized context. |
| FR-M07-002 | MUST | 9 | Simplified explanations. Real-life examples. | Simplification preserves meaning and labels illustrative examples. |
| FR-M07-003 | MUST | 9 | Multilingual explanations. Source citations. Book-specific context. | A requested language retains resolvable references to the same book. |
| FR-M07-004 | MUST | 9 | Insufficient-evidence handling. | An unanswerable question elicits an evidence gap. |

## M08 — AI VOICE LEARNING ASSISTANT

- Inputs — Permitted audio, language, book and intended action.
- Expected output — Transcript, validated spoken or text reply and proposed update.
- Dependencies — M07, progress and notes controls, M11 for oral assessment.
- Failure behavior — Offer editable text when speech fails or permission is denied.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M08-001 | MUST | 10 | Voice-based questions. Speech-to-Text. Text-to-Speech. Conversational learning. Spoken explanations. | Transcribe a question, preserve follow-up context and speak only a validated reply. |
| FR-M08-002 | MUST | 10 | Voice notes. | Save a confirmed voice note to the intended book. |
| FR-M08-003 | MUST | 10,11 | Voice-based assessment responses. | Attach a confirmed oral response to the intended question. |
| FR-M08-004 | MUST | 10 | Voice-based reading progress updates. | A confirmed spoken range updates only its journey. |
| FR-M08-005 | MUST | 10 | Tamil, English and mixed-language interaction. Text fallback when voice services are unavailable. | Test all three language modes and disable speech to exercise text fallback. |

## M09 — INTELLIGENT NOTES MANAGER

- Inputs — Text, audio, selections, locations and book ID.
- Expected output — Editable, searchable and exportable annotations.
- Dependencies — M06 or physical references, M08 for speech.
- Failure behavior — Preserve distinct entries when matches are uncertain.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M09-001 | MUST | 8 | Text notes. | A typed entry persists. |
| FR-M09-002 | MUST | 10 | Voice notes. | A voice entry retains the confirmed transcript. |
| FR-M09-003 | MUST | 8 | Highlights. Bookmarks. Book-specific organization. Concept categorization. | Retrieve marks by book and concept without cross-book leakage. |
| FR-M09-004 | MUST | 8 | Semantic duplicate detection. Searchable annotations. Source references. | Search locates a sourced note and flags a paraphrase without merging. |
| FR-M09-005 | MUST | 8 | Edit, export and deletion controls. | Edit, export and delete an owned entry and verify its absence in subsequent searches. |

## M10 — PHYSICAL READING TRACKER

- Inputs — Edition, start and end, duration, manual or spoken report.
- Expected output — Validated session and synchronized progress.
- Dependencies — M04 identity, M08 for speech.
- Failure behavior — Queue offline updates privately and flag edition conflicts.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M10-001 | MUST | 7 | Manual reading progress updates. | Accept a valid manual session. |
| FR-M10-002 | MUST | 10 | Voice-based progress updates. | Confirm spoken progress before changing the record. |
| FR-M10-003 | MUST | 7 | Start-page and end-page entry. Session duration entry. Physical book edition identification. | Reject reversed ranges, negative time and mismatched editions. |
| FR-M10-004 | MUST | 7 | Duplicate session detection. Reading progress synchronization. Offline reading journey support. | Reconnecting and replaying the same offline entry credits it once. |

## M11 — ADAPTIVE QUIZ ENGINE

- Inputs — Completed units, settings, genre, evidence and responses.
- Expected output — Questions, scores where valid, feedback and history.
- Dependencies — M05, progress, M07 and optionally M08.
- Failure behavior — Skip unsupported questions and flag uncertain rubric judgments.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M11-001 | MUST | 11 | Default checkpoint after every five completed pages. Configurable page, chapter or session checkpoints. | Offer after five completed pages or the configured unit without blocking reading. |
| FR-M11-002 | MUST | 11 | Multiple-choice questions. Short-answer questions. Descriptive questions. | Present each written format with an evidence reference. |
| FR-M11-003 | COULD | 11 | Optional oral answers. | A declined oral option leaves written input available. |
| FR-M11-004 | MUST | 11 | Genre-appropriate questions. Corrective explanations. Assessment history. Adaptive question selection. | A prior mistake influences the next eligible question and appears with correction in history. |

## M12 — COMPREHENSION AND KNOWLEDGE GAP ENGINE

- Inputs — Answers, independent explanations, prerequisites and evidence.
- Expected output — Qualified gap findings, correction and reassessment.
- Dependencies — M11 history and M07 retrieval.
- Failure behavior — Mark insufficient evidence instead of inferring mastery.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M12-001 | MUST | 12 | Identify missing concepts. Detect possible misconceptions. Identify prerequisite weaknesses. | Tie each suspected gap to a response and distinguish missing prerequisites. |
| FR-M12-002 | MUST | 12 | Retrieve relevant evidence. Provide personalized corrective explanations. Reassess previously misunderstood concepts. | Retrieve a supporting passage, explain and retest the concept. |
| FR-M12-003 | MUST | 12 | Track independent explanation ability. Distinguish recognition from actual understanding. | Record separate evidence for recognition and unaided explanation. |

## M13 — SPOILER-SAFE FICTION ENGINE

- Inputs — Authorized position, edition, events and query.
- Expected output — Bounded timeline, relationships, recap or safe deferral.
- Dependencies — M05, progress and M07.
- Failure behavior — Defer future-sensitive requests when the boundary is uncertain.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M13-001 | MUST | 12 | Character extraction. Character relationship mapping. Story timeline tracking. Previously revealed event tracking. | Check characters, links and event order against revealed scenes. |
| FR-M13-002 | MUST | 12 | Progress-bounded summaries. Spoiler-safe questions. Spoiler-aware retrieval and output validation. | Verify no later fact in recap, question, retrieved evidence or final answer. |

## M14 — PERSONALIZED MEMORY DIGITAL TWIN

- Inputs — Dated recall outcomes, concept ID and remaining time.
- Expected output — Review queue, estimated retention and uncertainty.
- Dependencies — M11, M12 and M02.
- Failure behavior — Start uncalibrated when history is absent.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M14-001 | MUST | 13 | Concept-specific recall history. Estimated memory retention. Spaced repetition scheduling. | A dated response affects only its concept and results in a reproducible due date. |
| FR-M14-002 | MUST | 13 | Concept-specific revision priority. Assessment-driven memory updates. Time-budget-aware review. | A limited review window selects prioritized items within available minutes. |
| FR-M14-003 | MUST | 13 | Cold-start handling. Uncertainty handling. | An unseen concept shows uncertainty without a precise estimate. |

## M15 — INTELLIGENT RESUME AND RECOVERY

- Inputs — Activity dates, journey state, position and time.
- Expected output — Encouragement, bounded recap, optional check and revised plan.
- Dependencies — M02, M03, M07, M08, M11 and M13 where applicable.
- Failure behavior — Offer a position-only restart if text is absent.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M15-001 | MUST | 15 | Detect reading inactivity using reliable initial rules. Provide non-punitive encouragement. Generate progress-specific recaps. | A qualifying gap offers a neutral restart at the saved position. |
| FR-M15-002 | COULD | 15 | Conduct optional recall checks. | Declining the check leaves recall unchanged. |
| FR-M15-003 | MUST | 15 | Identify forgotten concepts. Generate audio recaps. Recalculate remaining reading schedules. | A missed concept informs an authorized audio recap and remaining schedule. |
| FR-M15-004 | MUST | 15 | Respect voluntary pause or abandonment decisions. | Suppress recovery for paused or discontinued journeys. |

## M16 — PERSONAL KNOWLEDGE GRAPH

- Inputs — Allowed passages, entities and concept evidence.
- Expected output — Searchable graph with provenance and personal learning states.
- Dependencies — M07, M12, M13 and M14.
- Failure behavior — Keep ambiguous nodes separate and omit unsupported edges.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M16-001 | MUST | 14 | Concept extraction. Entity relationships. Prerequisite relationships. Cross-book connections. | Inspect entity, prerequisite and cross-book links against cited passages. |
| FR-M16-002 | MUST | 14 | Semantic duplicate identification. Source provenance. Personal concept mastery states. | Review a near-duplicate without losing provenance or overwriting personal state. |
| FR-M16-003 | MUST | 14 | Graph visualization. Searchable personal knowledge. | Search for a concept and open its graph neighborhood. |

## M17 — KNOWLEDGE-TO-ACTION ENGINE

- Inputs — Genre, supported concept, goal and response.
- Expected output — Exercise, reflection or scenario and feedback.
- Dependencies — M05, M07 and M12.
- Failure behavior — Request context or omit unsupported tasks.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M17-001 | MUST | 16 | Practical learning activities. Technical coding exercises when appropriate. Real-life scenarios. | Match an exercise or scenario to the chosen genre and goal. |
| FR-M17-002 | MUST | 16 | Reflection questions. Application-focused assessments. Personal goal connections. Feedback on practical decisions. | Evaluate a practical decision and offer an appropriate reflection. |

## M18 — FINAL ASSESSMENT AND TEACH-BACK

- Inputs — Completion, genre, consent, written or oral explanation and evidence.
- Expected output — Follow-ups, completion and gap report with revision suggestions.
- Dependencies — M08, M11, M12, M14 and M17.
- Failure behavior — Report unassessed areas when declined or uncertain.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M18-001 | COULD | 16 | Optional genre-appropriate final assessment. | Declining leaves book completion intact. |
| FR-M18-002 | MUST | 16 | Written explanations. Oral explanations. AI follow-up questioning. Concept recall evaluation. Practical understanding evaluation. | Compare written and spoken teach-back with a relevant follow-up and separate recall and use judgments. |
| FR-M18-003 | MUST | 16 | Knowledge gap report. Post-completion revision suggestions. Completion report. | Report supported gaps and suggest review without assuming mastery. |

## M19 — PROGRESS AND MOTIVATION DASHBOARD

- Inputs — Authenticated library, plans, sessions, reviews and assessments.
- Expected output — Progress views, reports, encouragement, graph links and exports.
- Dependencies — M02, M03, M09, M11, M14, M16 and M18.
- Failure behavior — Show empty or unavailable states for missing records.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M19-001 | MUST | 17 | Personal reading library. Multiple active book journeys. Per-book progress bars. Planned and completed sessions. Reading time. | Compare two books, their session counts and time with saved records. |
| FR-M19-002 | MUST | 17 | Assessment history. Revision status. Knowledge graph access. Learning reports. | Open the corresponding assessment, revision, graph and learning records. |
| FR-M19-003 | MUST | 17 | Personalized encouragement. Data exports. | Check that encouragement and export match the owner’s history. |

## M20 — AUTONOMOUS ORCHESTRATOR AND VALIDATOR

- Inputs — Authenticated intent, evidence, workflow state, limits and usage.
- Expected output — Validated decision, controlled call or denial and audit record.
- Dependencies — All participating modules and earlier authorization and budget controls.
- Failure behavior — Stop unsafe actions and recover from confirmed state with bounded retries.

| ID | Priority | Stage | Required behavior | Acceptance observation |
|---|---|---|---|---|
| FR-M20-001 | MUST | 18 | Workflow routing. Controlled AI-agent coordination. Deterministic decision enforcement. API gateway. | A proposed action goes through the gateway and cannot override Python. |
| FR-M20-002 | MUST | 18 | Usage ledger. Credit-budget protection. | A reservation prevents a competing request from exceeding the cap. |
| FR-M20-003 | MUST | 18 | Retry and timeout management. API health monitoring. Error handling. Safe workflow recovery. | Simulate an outage and verify bounded attempts and single recovery. |
| FR-M20-004 | MUST | 18 | Access-control validation. Source-grounding validation. Reading-position validation. Audit records. | Deny wrong-owner, unsupported and future-context actions and inspect redacted audit reasons. |

## Non-functional controls

Each control applies to the relevant modules from their first delivery. Stage 2 establishes shared security and persistence. Stage 19 verifies the integrated controls. SHOULD deviations require documented justification.

### Security

- NFR-001 **MUST** — Secure authentication.
- NFR-002 **MUST** — Backend authorization.
- NFR-003 **MUST** — User-specific content isolation.
- NFR-004 **MUST** — Book-specific retrieval boundaries.
- NFR-005 **MUST** — Secure credential management.
- NFR-006 **MUST** — File upload validation.
- NFR-007 **MUST** — Protection against malicious document instructions.
- NFR-008 **MUST** — Input validation.
- NFR-009 **MUST** — Rate limiting.
- NFR-010 **MUST** — Data deletion and export.

### Reliability

- NFR-011 **MUST** — Reproducible calculations.
- NFR-012 **MUST** — Idempotent state updates where required.
- NFR-013 **MUST** — Safe handling of interruptions.
- NFR-014 **MUST** — Duplicate session prevention.
- NFR-015 **MUST** — Graceful degradation.
- NFR-016 **MUST** — Reliable persisted reading progress.
- NFR-017 **MUST** — Recovery after AI service failures.

### Usability

- NFR-018 **MUST** — Responsive desktop and mobile support.
- NFR-019 **MUST** — Clear learning workflows.
- NFR-020 **MUST** — Accessible text and controls.
- NFR-021 **MUST** — Minimal reading interruptions.
- NFR-022 **MUST** — Optional quizzes and notifications.
- NFR-023 **MUST** — User-controlled learning intensity.
- NFR-024 **MUST** — Informative loading and error states.

### Performance

- NFR-025 **MUST** — Responsive interactive reading.
- NFR-026 **MUST** — Background ingestion for large documents.
- NFR-027 **SHOULD** — Caching.
- NFR-028 **MUST** — Efficient retrieval.
- NFR-029 **MUST** — Controlled LLM context sizes.
- NFR-030 **SHOULD** — Streaming where appropriate.

Do not invent latency, throughput or concurrency guarantees before measuring them.

### Explainability

- NFR-031 **MUST** — Source citations.
- NFR-032 **MUST** — Schedule calculation explanations.
- NFR-033 **MUST** — Revision recommendation explanations.
- NFR-034 **MUST** — Assessment rubrics.
- NFR-035 **MUST** — Visible uncertainty where appropriate.
- NFR-036 **MUST** — Auditable data and decisions.

### Privacy

- NFR-037 **MUST** — Minimize unnecessary external processing.
- NFR-038 **MUST** — Obtain appropriate permission for user uploads.
- NFR-039 **MUST** — Avoid sending unrelated private content to AI providers.
- NFR-040 **MUST** — Keep reading histories, notes and assessments private.

Verify with owner and non-owner sessions, malformed uploads, duplicate operations, interruption and restart, keyboard and mobile walkthroughs, context and cache inspection, citation tracing and external payload review. Keep credentials server-side and out of logs. Validate actual file type, size and parse safety before processing. Require permission for external processing, minimize sent spans and scope caches by owner, book and reading boundary. On deletion remove associated private derivatives from search and caches. See the [evaluation plan](ACCEPTANCE_CRITERIA.md) for evidence rules.
