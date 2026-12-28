# Stage 4 | Local document processing

The existing FastAPI application authenticates a library owner before inspecting an attachment. The UI asks separately about local processing and external disclosure. The library entry is never created or edited during upload. PostgreSQL stores original bytes, state and output. A separate Python process performs local extraction. No browser needs to remain connected.

```mermaid
sequenceDiagram
    actor Owner
    participant UI as Library
    participant API as FastAPI
    participant DB as Private PostgreSQL
    participant W as Local worker
    participant P as Parser process
    Owner->>UI: Select saved entry, file and local permission
    UI->>API: Multipart POST
    API->>DB: Verify session, owner and duplicate scope
    API->>P: Inspect bounded file
    P-->>API: Valid format or safe rejection
    API->>DB: Commit original and queued job atomically
    API-->>UI: Stable document ID
    W->>DB: Claim queued row, mark running
    W->>P: Checksum, inspect and extract
    P-->>W: Source units and quality observations
    W->>DB: Conditional completion for current attempt
    UI->>API: Owner status and verification preview
    opt Unresolved evidence
        Owner->>UI: Correct from source or request one external page
        UI->>API: Explicit action on one location
        API->>DB: Check owner, state and permissions
        Note over API,DB: Paid path disabled without cost and consent checks
    end
```

## Component boundaries

- [API](../backend/ingestion/api.py) validates the selected library identity, permissions, MIME, extension and signatures. Display names cannot select filesystem paths. New uploads use a per-owner transaction lock. Duplicate submission returns the existing record for the same book and checksum.
- [Process limits](../backend/ingestion/sandbox.py) run inspectors and extraction in isolated child processes with restricted environment variables, wall timeouts and sampled working-set checks. See [security limits](DOCUMENT_INGESTION_SECURITY.md).
- [Routing](../backend/ingestion/extract.py) inspects each PDF page. PyMuPDF retains available native blocks, geometry, outline, declared labels and image regions. Reliable native text avoids OCR. Weak text triggers grayscale rendering and local OCR unless visually blank. Layout, visual and contradictory evidence require review. The source document remains intact.
- [EPUB](../backend/ingestion/epub.py) reads validated ZIP members in memory and parses bounded XML. Spine order determines locations. Non-text and active structures are omitted or flagged. No link is followed.
- Local OCR loads hash-checked bundled PP-OCRv6 detection and recognition models and a line classifier via RapidOCR and ONNX Runtime CPU. EXIF orientation applies to photos. Images above 1800 pixels on the longest edge are reduced. Low grayscale variance triggers contrast stretching. There is no general deskew or handwriting guarantee.
- [Validation](../backend/ingestion/quality.py) checks location order, coverage and duplicate text independently of routing. [Schema](DOCUMENT_SCHEMA_AND_PROVENANCE.md) describes evidence. [Akshar](SARVAM_AKSHAR_INTEGRATION.md) has no automatic activation.

## Lifecycle and recovery

Run one [worker](../backend/ingestion/worker.py) per private installation. Each loop marks running claims older than four minutes failed, then locks the oldest available queued row with SKIP LOCKED. It increments attempt and commits before parsing. Only a matching running attempt may write output. Cancel or deletion prevents late results from becoming active. Cancellation does not immediately terminate an already running parser.

Valid transitions are queued to running, queued or running to cancelled, running to complete, review, confirm or failed, and failed or cancelled back to queued below three started attempts. A metadata title or PDF extent mismatch requires explicit confirmation or deletion. Confirmation leads to review or complete. Corrections resolve individual locations. An external result remains under review. The owner may delete in any state. Restart a stopped worker to recover queued and stale jobs. No automatic paid retries occur. For ambiguous financial outcomes consult the [budget guide](STAGE_04_API_BUDGET.md).
