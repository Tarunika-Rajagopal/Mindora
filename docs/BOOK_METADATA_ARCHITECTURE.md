# Stage 3 book metadata architecture

## Request flow and ownership

The Next.js /library client sends JSON to the same origin. FastAPI validates the session and derives the owner from the principal. A browser cannot nominate an owner or supply trusted source details. Python handles decisions. PostgreSQL stores only selected or manually entered snapshots. Metadata provides no content authorization.

```mermaid
sequenceDiagram
    actor Reader
    participant UI as Next.js
    participant API as FastAPI
    participant Search as Owner cache and tickets
    participant OL as Open Library
    participant DB as PostgreSQL
    Reader->>UI: Open private library
    UI->>API: GET library/books
    API->>DB: List for authenticated owner
    DB-->>UI: Saved views via API
    alt Search and select
        UI->>API: POST books/search
        API->>Search: Validated query and owner
        opt Cache miss and admissible request
            Search->>OL: Fixed HTTPS metadata request
            OL-->>Search: Edition observations
        end
        Search-->>API: Ranked views and temporary IDs
        API-->>UI: Candidates, warnings and provider status
        Reader->>UI: Choose one edition
        UI->>API: POST library/books with candidate ID
        API->>Search: Resolve ID for owner before expiry
    else Manual entry
        UI->>API: POST library/books/manual with title and optional fields
        API->>API: Validate and mark as manual
    end
    API->>DB: Insert under session owner
    DB-->>API: Permanent UUID or duplicate
    API-->>UI: Saved view or conflict
```

## Provider adapter and normalization

[Provider.search](../backend/catalog/providers.py) takes Query and returns Edition observations or a typed Failure. Only OpenLibrary is registered by [create_app](../backend/main.py). The separate GoogleBooks adapter is limited to fixture verification here. [Provider report](METADATA_PROVIDER_REPORT.md) covers access and restrictions.

The query validator accepts one search mode. The provider parses bounded responses, verifies edition keys and ISBN claims, maps languages and preserves original date and language values. Work results expand to edition candidates. Only a verified edition ID can be selected from Open Library. Manual entry bypasses the search engine completely. See [schema](METADATA_SCHEMA_AND_PROVENANCE.md).

## Ranking and edition resolution

[rank](../backend/catalog/domain.py) compares normalized text using Unicode NFKC, case folding and collapsed whitespace. The descending score uses ISBN match, exact title, author substring, title similarity, language preference and count of populated ISBN, publisher, pages and date fields in that order. Stable ties use origin, record and serialized fields excluding retrieval time. The top 12 observations are returned. Equal titles do not establish identity. Explicit selection binds a snapshot to a fresh permanent ID.

## Cache and failure handling

[Search](../backend/catalog/search.py) hashes owner and normalized query dimensions under the provider name. A per-source lock serializes requests and rechecks hits. A shared lock protects bounded process-local state. Positive results expire after the configured TTL. Each search creates fresh owner-bound selection tickets. Failures are reported by source when another succeeds. Total failure returns 429 or 503 and leaves manual entry available. Limits, expiry, restart behavior and test startup are in the [operations guide](BOOK_METADATA_ACQUISITION.md). Multiple workers would need coordinated state.
