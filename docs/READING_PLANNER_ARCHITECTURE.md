# Stage 6 | One calendar per reader

The authenticated library opens a single workspace for one or more saved editions. Each reader and book UUID pair identifies a journey. A version records the complete calendar, so an added book cannot use a second independent daily allowance.

```mermaid
flowchart LR
 UI[Library planner] --> API[Session and plan API]
 API --> DB[(PostgreSQL)]
 DB --> Context[Library, document anchors, genre policy]
 Context --> Domain[Goals and estimates]
 Domain --> EDF[Window proofs and packing]
 EDF --> Check[Independent validator]
 Check --> API
```

```mermaid
sequenceDiagram
 Reader->>API: Preview complete goal set
 API->>DB: Check ownership and current version
 API->>Engine: Estimate, allocate and validate
 Engine-->>Reader: Schedule and signature or explanation
 Reader->>API: Explicit confirmation with original inputs
 API->>DB: Lock reader and reread state
 API->>Engine: Recalculate and validate
 API->>DB: Append version and members atomically
 API-->>Reader: Confirmed version or conflict
```

For one title, verify edition and range, supply time or a target and inspect estimates. For several, retain existing active and paused books, add separate windows and review aggregate usage. Cancel discards the proposal. No persisted preview, background solver or inference service. The signed preview expires in ten minutes. The signing key is process-local, so restart or worker changes require another preview.

See [domain](PLANNING_DOMAIN_MODEL.md), [algorithm](SCHEDULING_ALGORITHM.md), [adaptation](ADAPTIVE_REPLANNING.md) and [verification](STAGE_06_VALIDATION.md).
