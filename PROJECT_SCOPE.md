# BIBLION — Project scope freeze

**Stage 0 · Specification only · Stage 1 remains locked.** All later stages require explicit project-owner approval in order. No paid calls in Stage 0. The proposed development cap is 650 credits with a protected 450-credit reserve.

Python controls authorization, calculations and state transitions. LLM outputs are proposals subject to validation. Metadata never grants full-text access. Use only authorized, owner-scoped evidence within the permitted reading position.

[Scope](PROJECT_SCOPE.md) · [Requirements](REQUIREMENTS.md) · [Registry](MODULE_REGISTRY.md) · [Acceptance](ACCEPTANCE_CRITERIA.md)

## Problem and objectives

Reading tools can lose continuity between choosing a book, making time for it, understanding passages and remembering lessons. BIBLION serves recreational readers, students, independent learners and professionals reading on screen, in print or across both. Tamil, English and mixed-language interactions support readers moving between languages.

**Project Name:** BIBLION

**Project Description:** Hybrid, Multilingual, Agentic Reading Intelligence Platform.

**Core Objective:** Help users read more books, understand what they read, retain important knowledge, complete reading goals and apply learned concepts where appropriate.

**Project Type:** Hybrid software consisting of:

- Web application.
- Mobile-responsive reading experience.
- Agentic AI system.
- Deterministic Python decision engines.
- Machine learning and NLP components.
- Retrieval-Augmented Generation.
- Multilingual voice intelligence.
- Document processing and computer vision.
- Personal memory modelling.
- Knowledge graphs.
- Adaptive learning and assessment.

The system must not become merely a book recommendation website, PDF chatbot, book summarizer or reading tracker.

It must manage the complete reading and learning lifecycle.

## Scope boundary

The complete functional scope is M01–M20 in the [module registry](MODULE_REGISTRY.md). The [requirements](REQUIREMENTS.md) specify evidence states, learning policies and ownership. The [acceptance plan](ACCEPTANCE_CRITERIA.md) defines gates.

Excluded are substitute-book recommendation flows, compulsory examinations, unauthorized acquisition, piracy, DRM bypass, clinical memory claims, autonomous model writes and unvalidated predictive abandonment. Native app development is outside the approved responsive web/PWA direction. Stage 0 excludes repository audit, setup, application code, model downloads, service integration and deployment.

## Reading lifecycle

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

## Governance

Strictly follow these rules throughout the project:

1. Do not change the approved development roadmap.
2. Do not skip, reorder, merge or prematurely execute stages.
3. Do not add or remove functional modules without explicit approval.
4. Work only within the currently authorized stage.
5. Preserve all approved functionality during later development.
6. Do not fabricate test results, benchmarks, implementation status or performance claims.
7. Do not present mock functionality as real functionality.
8. Do not allow LLMs to independently control authoritative calculations.
9. Use source-grounded AI reasoning wherever book-specific knowledge is involved.
10. Maintain reproducible development and evaluation records.
11. Report uncertainties, limitations and unresolved requirements honestly.
12. Stop after each stage and wait for explicit approval.
13. Do not consume paid API credits unless the current stage authorizes live API testing.
14. Never expose credentials, API keys, private documents or user information.
15. Do not install unnecessary frameworks or create redundant architecture.
16. Do not overwrite existing unrelated project files.

Any material change to the locked scope requires approval from the project owner.

## Locked roadmap

The following roadmap is immutable unless explicitly authorized by the project owner.

| Stage | Stage Name |
|---|---|
| 0 | Project Scope Freeze |
| 1 | Repository Audit and Environment Setup |
| 2 | System Architecture, Authentication and Database |
| 3 | Book Metadata Acquisition |
| 4 | Hybrid Document Ingestion |
| 5 | Book Motivation and Genre Intelligence |
| 6 | Adaptive Single-Book and Multi-Book Planner |
| 7 | Digital Reader and Physical Reading Tracker |
| 8 | Notes, Highlights and Session Management |
| 9 | RAG and AI Text Reading Assistant |
| 10 | Multilingual AI Voice Assistant |
| 11 | Adaptive Quiz Engine |
| 12 | Comprehension, Knowledge Gaps and Spoiler Safety |
| 13 | Personalized Memory Digital Twin |
| 14 | Personal Knowledge Graph |
| 15 | Intelligent Resume and Book Recovery |
| 16 | Knowledge Application and Final Assessment |
| 17 | Final Reading Intelligence Dashboard |
| 18 | Autonomous Orchestration and API Gateway |
| 19 | Complete Testing, Security and Robustness |
| 20 | Hackathon Packaging and Final Demonstration |

Current authorized stage: Stage 0.

All remaining stages must remain locked.

## Hybrid technology direction

Core direction covers the responsive web reader, Python services, PostgreSQL and private storage, local extraction, hybrid retrieval, initial graph, approved memory scheduler, validated workflows, provider roles and testing below. These are planning choices, not installed dependencies.

Conditional tools include spaCy by task, Scikit-learn only with adequate data, NumPy and Pandas where analysis requires them, OR-Tools for justified optimization, Redis for justified caching or jobs, selective Parse for difficult material and GitHub Actions where useful. Neo4j requires justification and approval. Samvaad remains optional. WebSockets and streaming apply where interactive delivery needs them.

Document the following proposed technology stack.

Actual dependency versions and compatibility must be verified in Stage 1.

### Frontend

- Next.js.
- React.
- TypeScript.
- Tailwind CSS.
- Recharts.
- PDF.js.
- epub.js.
- Mobile-responsive PWA.

### Backend

- Python.
- FastAPI.
- Pydantic.
- SQLAlchemy.
- Alembic.
- WebSocket support.

### Primary AI provider

- Sarvam 105B for language tasks.
- Saaras v4 for Speech-to-Text.
- Bulbul v4 Flash for Text-to-Speech.
- Sarvam Document AI Parse.
- Sarvam Translate.

Model identifiers, availability, rates and compatibility must be verified before integration.

Do not silently substitute providers or model versions.

### AI/ML and NLP

- Py-FSRS.
- Sentence Transformers.
- spaCy where appropriate.
- Scikit-learn where adequate data exists.
- NumPy.
- Pandas.

### Retrieval and Knowledge Graphs

- Qdrant as the preferred vector store.
- BM25 or equivalent keyword retrieval.
- Hybrid retrieval.
- NetworkX for initial knowledge graphs.
- Neo4j only if its complexity is justified and approved.
- React Flow for interactive graph visualization.

### Agentic Orchestration

- Python-controlled workflow rules.
- LangGraph.
- Pydantic structured outputs.
- Google OR-Tools where constraint optimization is justified.

### Document Processing

- PyMuPDF.
- EbookLib.
- PaddleOCR.
- OpenCV.
- Pillow.
- Selective Sarvam Document AI.

### Data and Storage

- PostgreSQL.
- Private file storage.
- Qdrant.
- Redis if justified by caching or background processing requirements.

### Testing and Deployment

- Pytest.
- Playwright.
- Vitest.
- Ruff.
- ESLint.
- Docker.
- Docker Compose.
- Git and GitHub.
- GitHub Actions where appropriate.

Do not install or configure these technologies in Stage 0.

Record them as the approved technical direction, distinguishing core dependencies from optional supporting technologies.

## Credit policy

Reported project budget: 1,100 Sarvam credits.

The actual credit balance, model availability and provider prices remain subject to verification.

Proposed initial development spending cap: 650 credits.

Protected reserve: 450 credits.

| Stage Group | Proposed Maximum Credits |
|---|---:|
| Stages 0–3 | 20 |
| Stages 4–6 | 90 |
| Stages 7–10 | 250 |
| Stages 11–14 | 90 |
| Stages 15–17 | 80 |
| Stages 18–20 | 120 |
| Protected reserve | 450 |
| Total | 1100 |

Define these future protections:

- Central API usage ledger.
- Per-service consumption tracking.
- Token tracking.
- Speech duration tracking.
- TTS character tracking.
- Document-page tracking.
- Pre-call cost estimates where possible.
- Concurrent request budget reservations.
- Configurable spending limits.
- Bounded retries.
- Caching.
- Safe quota-exhaustion handling.
- Rate-limit handling.
- Authentication failure handling.
- Provider health checks.
- Local or text-mode fallback.
- User approval before releasing the protected reserve.

Stage 0 must make zero paid API calls.

Do not request, print or expose actual API credentials.

Stage allocations are ceilings shared across the listed stages, never permission to spend. Before any approved paid use, verify balance and tariffs, check service and group limits, and reserve a conservative bound atomically against remaining development funds. Block unbounded calls. Reconcile actual usage by operation, retain uncertain liabilities until resolved and charge retries against the same limits. Never release reserve automatically.

## Assumptions and limitations

Reader-supplied rights, extent, pace and edition can be uncertain. Confirm mappings before joining formats. Learning findings depend on available evidence. Retention benefit, perfect spoiler prevention and provider performance are unproven. Stage 1 must verify versions and compatibility. Provider identifiers, availability, pricing and balance require verification before use. Benchmark sets, measured targets, inactivity rules, pace defaults and review margins remain open within the locked scope.
