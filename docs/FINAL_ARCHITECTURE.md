# BIBLION architecture

## Trust boundaries

```mermaid
flowchart LR
 R[Reader] --> UI[Next.js on loopback]
 UI -->|Same origin rewrite| A[FastAPI]
 A --> S[Session and request checks]
 S --> O[Owner and scope checks]
 O --> P[(PostgreSQL)]
 O --> L[Local inference and deterministic rules]
 O --> G[Consent and budget gate]
 G --> H[Bounded HTTP transport]
 H --> V[Sarvam optional]
 O --> C[Metadata lookup]
 C --> H
 H --> B[Open Library]
 P --> W[Worker]
 W --> X[Bounded PDF EPUB OCR subprocess]
 X --> P
```

## Reader evidence flow

```mermaid
flowchart TD
 B[Book and edition] --> I[Genre and motivation]
 I --> Plan[Shared calendar and deadlines]
 B --> D[Validated upload]
 D --> U[Units and extraction evidence]
 U --> F[Version and reading boundary]
 Claims[Confirmed coverage and position] --> F
 F --> Q[Authorized sentence set]
 Q --> T[MiniLM plus lexical ranking]
 T --> A[Checked quotation or abstention]
 Q --> K[Checkpoint and rubric]
 K --> E[Attempts and possible gaps]
 E --> M[FSRS review with explicit rating]
 E --> N[NetworkX graph with typed edges]
 Q --> N
 E --> P[Practice and optional teach-back]
 M --> R[Recovery and suggested review]
 Plan --> R
 Claims --> R
 R --> V[Reader approves next step]
 V --> W[Workflow receipt]
 Claims --> Dashboard[Dashboard and local JSON]
 P --> Dashboard
 M --> Dashboard
```

The browser loads /api/v1 through frontend/next.config.mjs. Python owns calculations and state changes. Middleware validates request origin and write headers. Session and book checks scope private queries. The integration boundary is not a general agent runtime. Suggested actions are allowlisted. The owner lock and PostgreSQL receipt share the transaction with graph refresh. A failed savepoint can be retried once on a local connection or timeout error. Unknown provider charges remain held.

The worker validates document format and resource limits. Reading events and positions are separate. Eligible blocks must match the document stamp and reading claims. Fiction clips to the confirmed continuous prefix. Text, notes and uploaded instructions have no tool authority. The assistant combines lexical and multilingual vector rankings, validates support and returns bounded passages or an evidence gap. Optional speech takes confirmed input, then uses the same scoped query. The optional paid route is disabled by default. Each review uses observed results or explicit self-ratings. Retrieval accuracy and retention estimates are different measurements.

## Storage and implementation

[18 tables and indexes](FINAL_SCHEMA.md) are generated from backend/models.py. Follow migrations 0001_identity through 0012_gateway for grants and constraints. Users and sessions establish owner identity. Composite book and document keys scope annotations, claims, positions, quiz attempts, teachbacks, review events and maps. Plan versions are preserved. The two provider ledgers coordinate reservations. The audit stores redacted decisions, not raw prompts. See [module contracts](FINAL_MODULES.md), [HTTP reference](FINAL_API.md) and [the limits of the evaluation](FINAL_AI_EVALUATION.md).
