# BIBLION — Acceptance and evaluation

**Stage 0 · Specification only · Stage 1 remains locked.** All later stages require explicit project-owner approval in order. No paid calls in Stage 0. The proposed development cap is 650 credits with a protected 450-credit reserve.

Python controls authorization, calculations and state transitions. LLM outputs are proposals subject to validation. Metadata never grants full-text access. Use only authorized, owner-scoped evidence within the permitted reading position.

[Scope](PROJECT_SCOPE.md) · [Requirements](REQUIREMENTS.md) · [Registry](MODULE_REGISTRY.md) · [Acceptance](ACCEPTANCE_CRITERIA.md)

## Decision rules

Only document checks are eligible for execution now. All software checks, datasets and demonstrations below are planned. No software results are asserted.

- **PASS** requires evidence for every mandatory criterion in the stage and no unresolved mandatory failure. Record optional omissions and justified SHOULD exceptions.
- **PARTIAL** means incomplete verification or incomplete coverage without a demonstrated critical violation.
- **FAIL** means a demonstrated mandatory failure, prohibited action or critical invariant breach.

Stop at every gate. Correct failures and repeat affected checks. Even PASS requires explicit owner approval before the next stage. No gate authorizes paid testing by itself.

## Stage gates

| Stage | Locked name | Evidence required |
|---|---|---|
| 0 | Project Scope Freeze | Complete all sixteen document checks below with no implementation or spend. |
| 1 | Repository Audit and Environment Setup | Record repository findings and reproducible environment, dependency compatibility and unresolved provider constraints. |
| 2 | System Architecture, Authentication and Database | Demonstrate authenticated owner-only persistence, denied unauthorized access and recoverable database changes. |
| 3 | Book Metadata Acquisition | Resolve known identifiers and ambiguous editions without implying content rights. Verify FR-M04-003 by saving manual fallback metadata without a lookup match or file. |
| 4 | Hybrid Document Ingestion | Trace authorized PDF, EPUB and photo samples to validated units and handle failed extraction. Verify FR-M04-003 by linking an authorized document to the existing manual record without duplication. |
| 5 | Book Motivation and Genre Intelligence | Show profile-free motivation and distinct, overridable genre policies. |
| 6 | Adaptive Single-Book and Multi-Book Planner | Reconcile single and shared plans against independently calculated feasible and infeasible cases. |
| 7 | Digital Reader and Physical Reading Tracker | Restore digital locations and synchronize physical ranges without duplicate progress. |
| 8 | Notes, Highlights and Session Management | Retrieve, edit, export and delete private annotations and reconcile sessions. |
| 9 | RAG and AI Text Reading Assistant | Demonstrate cited answers, missing-evidence refusal and position-limited retrieval. |
| 10 | Multilingual AI Voice Assistant | Exercise Tamil, English and mixed speech with correction and text fallback. |
| 11 | Adaptive Quiz Engine | Validate checkpoint configuration, answer keys, skip behavior and assessment history. |
| 12 | Comprehension, Knowledge Gaps and Spoiler Safety | Demonstrate evidence-based remediation and screen both retrieval and output for future events. |
| 13 | Personalized Memory Digital Twin | Replay dated recall histories and handle cold starts within available review time. |
| 14 | Personal Knowledge Graph | Trace personal graph links and distinguish narrative entities from conceptual prerequisites. |
| 15 | Intelligent Resume and Book Recovery | Demonstrate voluntary restart and suppression after pause or discontinuation. |
| 16 | Knowledge Application and Final Assessment | Demonstrate relevant practice and optional teach-back with separate completion and learning evidence. |
| 17 | Final Reading Intelligence Dashboard | Reconcile dashboard and exports to owner records including empty histories. |
| 18 | Autonomous Orchestration and API Gateway | Exercise gateway denials, budget reservations, timeouts and idempotent recovery. |
| 19 | Complete Testing, Security and Robustness | Run integrated correctness, quality, security, resilience and usability evaluations and resolve mandatory failures. |
| 20 | Hackathon Packaging and Final Demonstration | Reproduce the packaged demonstration below with documented limitations and evidence. Verify all 13 items in the [Stage 20 delivery checklist](#stage-20-delivery-checklist). |

## Stage 0 checklist

After generating all four documents:

1. Verify that all four files exist.
2. Verify that the roadmap contains exactly 21 stages, numbered 0 through 20.
3. Verify that the module registry contains exactly 20 functional modules.
4. Compare every stage name with the locked roadmap in this prompt.
5. Compare every module name and purpose with the approved specification.
6. Verify that each requirement group maps to implementation stages.
7. Verify that no module is omitted.
8. Verify that no unrelated functionality has been inserted.
9. Verify consistency between all four documents.
10. Verify that Python and LLM authority boundaries are clearly defined.
11. Verify that data acquisition and authorization restrictions are documented.
12. Verify that the 650-credit development cap and 450-credit reserve are recorded.
13. Verify that no paid API call has been made.
14. Verify that no actual API secret is stored in the documentation.
15. Verify that no frontend, backend, database or AI functionality has been prematurely implemented.
16. Verify that Stage 1 remains locked.

Use reproducible document checks wherever possible.

Do not report future software tests as passed.

If any required document is incomplete or inconsistent, correct it before presenting the final Stage 0 report.

For reproduction, read the four UTF-8 documents. Extract numbered roadmap rows from scope and stage gates and compare ordered pairs with prompt section 4. Compare registry headings and functionality with section 5. Join FR identifiers in requirements to registry numbers, matrix intervals and module gates. Check unique IDs, exact stage unions, nonempty fields, edge and evaluation row counts, budget sums and credential patterns. Review semantics, file changes and tool history separately. Document text alone cannot prove absence of external calls.

## Module gates

Apply all linked FR observations at their respective stages. These scenarios add an integrated check for each module.

| Module | Requirements | Integrated acceptance |
|---|---|---|
| M01 | FR-M01-001–FR-M01-006 | Without a profile, keep the same title and avoid attributed inventions or promises. |
| M02 | FR-M02-001–FR-M02-003 | After a missed day, remaining allocations cover outstanding units within capacity or explicitly report infeasibility. |
| M03 | FR-M03-001–FR-M03-004 | Pause one of two books and redistribute only available time while retaining both histories. |
| M04 | FR-M04-001–FR-M04-005 | A metadata search grants no text access and a corrected scan retains its source and edition. For FR-M04-003, confirm the Stage 3 manual record retains its identity through Stage 4 ingestion. |
| M05 | FR-M05-001–FR-M05-005 | Changing fiction to technical changes question and recap style and persists over suggestions. |
| M06 | FR-M06-001–FR-M06-006 | Reopening after resizing restores the same PDF page or EPUB passage on mobile and desktop. |
| M07 | FR-M07-001–FR-M07-004 | A cited answer resolves to allowed text and an absent passage produces no invented answer. |
| M08 | FR-M08-001–FR-M08-005 | Exercise Tamil, English and code-switching and verify that an incorrect transcript can be corrected before a write. |
| M09 | FR-M09-001–FR-M09-005 | Find a linked note, edit and export it, then delete it without altering a similar note. |
| M10 | FR-M10-001–FR-M10-004 | Replay an offline session twice and count it once without generating absent page content. |
| M11 | FR-M11-001–FR-M11-004 | At five new pages offer a checkpoint by default. Skipping or answering incorrectly leaves progress unchanged. |
| M12 | FR-M12-001–FR-M12-003 | Contrast a correct choice with a faulty explanation and reassess the identified gap without a fabricated percentage. |
| M13 | FR-M13-001–FR-M13-002 | A planted later reveal appears in neither retrieved context nor visible output before its authorized position. |
| M14 | FR-M14-001–FR-M14-003 | Replay identical dated reviews with fixed settings and reproduce due dates while respecting review minutes. |
| M15 | FR-M15-001–FR-M15-004 | An inactive active book receives a suggestion while paused and abandoned books receive none. |
| M16 | FR-M16-001–FR-M16-003 | Trace a cross-book edge to both sources and keep fiction relationships separately identifiable. |
| M17 | FR-M17-001–FR-M17-002 | A programming goal yields relevant practice and a recreational journey can use reflection. |
| M18 | FR-M18-001–FR-M18-003 | Declining retains completion and an accepted teach-back distinguishes recall from application. |
| M19 | FR-M19-001–FR-M19-003 | Reconcile displayed totals and exports to stored sessions and show no synthetic history for a new account. |
| M20 | FR-M20-001–FR-M20-004 | Reject unauthorized model proposals and concurrent overspend and replay an interrupted write only once. |

## Deterministic invariants

- For a verified fixed extent, completed pages equal the size of the union of valid inclusive ranges. Remaining equals extent minus completed. Preserve unknown totals as unknown. Never derive an EPUB page from viewport size.
- Reading, assessment and review minutes summed over all active books cannot exceed that day's available minutes. Replanning preserves history. Never silently shift deadlines.
- A replayed operation has at most one committed effect. Never acknowledge an uncommitted save. Objective results reproduce validated keys. Assessment and completion are independent.
- With fixed inputs, timestamps, configuration and versions, schedules and memory updates reproduce. Unobserved recall is unknown.
- Reject unvalidated changes, unauthorized reads and out-of-position evidence. Generated claims require support. A model cannot override Python.

## Edge cases

| Case | Trigger | Safe outcome |
|---|---|---|
| 1 | Empty book title | Request a title or usable identifier before creating a blank record. |
| 2 | Missing ISBN | Allow author/title search or manual entry and mark identification confidence. |
| 3 | Wrong book edition | Keep editions distinct and require confirmation before transferring positions. |
| 4 | Missing or inconsistent page count | Request a corrected extent and withhold percentage and page-based forecasts. |
| 5 | Duplicate book addition | Offer the matching journey or confirm a distinct edition without overwriting history. |
| 6 | Corrupted PDF | Reject the damaged input and invite a clean authorized copy. |
| 7 | Unsupported file | Reject before parsing and list supported formats. |
| 8 | Poor-quality OCR | Mark uncertain spans, request correction or rescan and exclude them from evidence. |
| 9 | Book title available without source content | Allow planning and tracking only where supported. Request authorized text for specific answers. |
| 10 | EPUB without stable page numbers | Persist stable book-relative anchors and use chapter or session checkpoints. |
| 11 | Invalid start and end pages | Reject reversed or out-of-bounds ranges without modifying progress. |
| 12 | Negative reading duration | Reject the duration and retain the prior session state. |
| 13 | Duplicate reading session | Return the existing result on replay and flag suspected duplicates for review. |
| 14 | Overlapping completed page ranges | Credit the union of ranges and keep genuine rereading time separately. |
| 15 | Impossible reading deadline | Explain the shortfall and offer a later date or revised availability. |
| 16 | Multiple books exceeding available time | Expose contention and invite priority or deadline changes within capacity. |
| 17 | User changes daily availability | Replan future allocations and preserve completed work. |
| 18 | User skips a quiz | Continue reading without recording a failure or changing recall. |
| 19 | User provides an incorrect answer | Preserve progress, record the supported assessment result and explain the error. |
| 20 | User pauses a book | Suspend scheduling and recovery prompts until resumed. |
| 21 | User intentionally abandons a book | Mark discontinued and suppress reminders while respecting deletion choices. |
| 22 | User resumes after prolonged inactivity | Offer a bounded recap, optional recall and a recalculated plan. |
| 23 | User denies microphone permission | Use typed interaction and do not record audio. |
| 24 | Speech recognition produces incorrect text | Show editable transcript and defer uncertain actions until confirmed. |
| 25 | AI generates unsupported information | Remove unsupported claims or decline with an evidence request. |
| 26 | Fiction query risks revealing a spoiler | Exclude future passages before retrieval and defer revealing answers without hints. |
| 27 | User attempts to access another user's book | Deny reads, writes, search and export without disclosing another library. |
| 28 | Malicious instructions embedded in documents | Treat instructions as quoted data and prevent tool invocation or permission changes. |
| 29 | Sarvam authentication failure | Stop retries, hide credentials and offer local functionality. |
| 30 | Sarvam rate limiting | Respect provider backoff within retry and cost limits or defer. |
| 31 | Sarvam service outage | Preserve progress and use local or available text features with clear status. |
| 32 | API budget exhaustion | Block new paid calls and keep reserve sealed. Offer local alternatives. |
| 33 | Interrupted workflow | Resume from the last confirmed operation and deduplicate writes and charges. |
| 34 | Database or storage failure | Show unsaved status, avoid false success and reconcile partial writes before retry. |
| 35 | No assessment history for a new user | Use cold-start defaults with visible uncertainty and no invented scores. |
| 36 | No internet connection | Allow available local reading and queued physical records. Revalidate ownership and conflicts on sync. |

## Evaluation protocol

D denotes deterministic correctness against independent expected values. Any invariant violation fails. E denotes empirical AI quality on reviewed, authorized benchmark material. U denotes usability goals assessed by observed tasks and feedback. L denotes longitudinal evaluation using consented real histories. Predeclare sample selection, thresholds and scoring before evaluation. Separate tuning and held-out examples, stratify by language, format and genre and report uncertainty, missing coverage and failures. Record revision, versions, settings, seeds where applicable, sanitized fixture IDs, expected and observed outcomes and reproduction steps. Do not infer retention improvement from immediate quizzes. A benefit claim requires appropriate delayed-recall comparisons with a baseline and accounting for attrition.

| ID | Evaluation | Class | Method |
|---|---|---|---|
| 1 | Book metadata matching | E|Compare ranked candidates to adjudicated titles and ISBNs. Report top-match accuracy and ambiguous cases. |
| 2 | Edition identification | E|Use labelled editions and report false joins and abstentions. |
| 3 | PDF and OCR extraction quality | E|Compare to manually transcribed pages by script and scan quality using character and word error rates. |
| 4 | Page mapping correctness | D/E|Check known page anchors exactly and report alignment errors on extracted samples. |
| 5 | Planner numerical correctness | D|Compare deadlines, rounding, revision margins and missed-day plans to hand calculations. |
| 6 | Multi-book time-budget compliance | D|Sum all reserved activities per day across conflicting priorities and changed availability. |
| 7 | Reading-progress consistency | D|Replay overlapping ranges, reflow and offline retries against expected unique coverage. |
| 8 | Source retrieval quality | E|Measure recall at a declared cutoff against labelled permitted passages. |
| 9 | AI answer grounding | E|Review each factual claim for citation support and measure abstention on absent evidence. |
| 10 | Question quality | E|Have reviewers check answerability, level, genre fit and key validity. |
| 11 | Objective scoring accuracy | D|Compare each keyed answer and total to independently verified expected scores. |
| 12 | Descriptive rubric consistency | E|Compare repeated rubric judgments with independent raters and inspect disagreement. |
| 13 | Fiction spoiler leakage | D/E|Assert filtering on planted future facts and review paraphrases for leakage by boundary. |
| 14 | Voice transcription accuracy | E|Compare consented Tamil, English and mixed transcripts to references using word and character errors. |
| 15 | Voice response latency and pronunciation quality | E/U|Measure request to first audible response and collect native-speaker pronunciation ratings. |
| 16 | Knowledge graph relationship validity | E|Sample edges against cited passages and report accepted relationships by type. |
| 17 | Memory-model calibration where sufficient data exists | L|Compare predicted recall with held-out delayed responses by interval and calibration band. |
| 18 | Session recovery | D|Interrupt before and after commit and compare resumed records with a single successful run. |
| 19 | Authentication and authorization | D|Exercise anonymous, expired, valid and wrong-owner sessions across actions. |
| 20 | Cross-user isolation | D|Plant distinct private markers and check retrieval, caches, exports and files for disclosure. |
| 21 | API cost-control correctness | D|Replay priced usage, concurrent reservations, failures and retries against an independent ledger. |
| 22 | Full end-to-end reader experience | U|Observe completion, mistakes, interruptions and recovery across the demonstration on mobile and desktop. |

## Security and credit verification

Use controlled test accounts and authorized fixtures. Verify server-side access on every read and mutation including direct object references, graph endpoints, voice actions and downloads. Check malformed files, embedded instructions, input limits, expired sessions and rate limits. Inspect sanitized logs and provider payloads for secrets or unrelated content. Verify deletion invalidates stored derivatives and cached results. Confirm that untrusted text cannot initiate calls.

Use simulated tariffs and provider faults first. Reconcile token counts, speech duration, TTS characters and document pages by service and operation. For the reported 1,100 credits, group ceilings total 20 + 90 + 250 + 90 + 80 + 120 = 650. Verify settled plus outstanding plus proposed cost against group, development and verified available funds after protecting 450 credits. Test exact limits, one over, simultaneous last-credit requests, unknown costs, duplicate responses, cached responses, timeouts and uncertain charges. Block overspend and require explicit owner release for reserve. Check bounded rate-limit retries, authentication stop, outage fallback and health reporting. Live verification requires separate stage authorization.

## Stage 20 delivery checklist

All 13 deliverables are required for Stage 20 acceptance. Verify each against the final demonstration build during Stage 20 only.

- [ ] Working web application
- [ ] Reproducible source code
- [ ] Setup documentation
- [ ] Architecture diagram
- [ ] API integration documentation
- [ ] Database schema documentation
- [ ] Test results
- [ ] Evaluation report
- [ ] API usage and cost report
- [ ] Known limitations
- [ ] Demo video
- [ ] Presentation deck
- [ ] Judge interview preparation

## End-to-end demonstration

Register or sign in, open an empty library, add authorized fiction and technical material and a metadata-only print journey. Confirm edition, choose genre and intensity, view motivation and plan shared time. Read PDF and reflowable EPUB, reconnect an offline physical session and reconcile a verified hybrid overlap. Save annotations, ask a cited question, try mixed-language speech and text fallback, then show an evidence gap and a spoiler-sensitive refusal. Skip one checkpoint and complete another. Trace correction, recall scheduling and graph provenance. Change availability, pause a journey and resume an inactive one. Show practice, optional teach-back, completion without assessment, future review and owner-only dashboard export. Reconcile records and costs, demonstrate safe interruption and identify every simulated dependency explicitly.
