# Metadata provider audit

Verified 2026-12-27 against official documentation and local configuration. Public documentation access was separate from book-data requests.

## Provider decision

[REQUIREMENTS.md](../REQUIREMENTS.md) lists potential sources under Metadata. FR-M04-001 requires title, author and ISBN search. FR-M04-003 requires manual fallback. FR-M04-005 covers edition identity and provenance here. The [frozen stage gate](../ACCEPTANCE_CRITERIA.md) specifies outcomes without naming a mandatory second source. S3-10 requires authorized adapters and S3-46 requires accurate live status. A live Google result is optional. No requirement was changed.

| Source | Adapter and configuration | Deterministic evidence | Live evidence |
|---|---|---|---|
| Open Library | Enabled by create_app. Public read access, optional OPEN_LIBRARY_CONTACT. | test_exact_lookup, test_title_author_unicode_pagination, test_errors, test_network and Edge fixtures | Earlier Stage 3 runs returned HTTP 200 twice for 9780141439518, one request per run. Title, author and work each yielded 12 candidates. |
| Google Books | GoogleBooks exists but is excluded from runtime search, cache and saved origins. The environment placeholder is inert. | test_google_fixture_only checks unconfigured failure, synthetic key sent in header only, query and normalized result. | No live verification. GOOGLE_BOOKS_API_KEY absent from process, no local .env and no configured OAuth path. No authorized non-billable credential available. |
| Manual | Local FastAPI and database only | test_private_library with zero providers and Edge manual form | No external access required. |

## Open Library

The [API policy](https://openlibrary.org/developers/api) supports low-volume public lookup. Default ceiling is one request per second, or three with identifying application and contact details. Use an identifying User-Agent with contact for frequent use, cache responses and use dumps for bulk access. The application spaces misses by 1.1 seconds per process. No paid tier or credential was used. This deployment is unsuitable as a high-volume upstream proxy.

The [Search API](https://openlibrary.org/dev/docs/api/search) supports bibliographic discovery. The [Books API](https://openlibrary.org/dev/docs/api/books) documents work editions and the legacy /api/books route used for ISBN. That legacy route may be retired. Fields can be missing and work author names may stand in for missing edition authors. Exact ISBN queries with contradictory identifiers are rejected.

[Licensing guidance](https://openlibrary.org/developers/licensing) disclaims new proprietary claims by the archive while recognizing possible third-party rights. The app retains selected bibliographic observations, attribution, source links and retrieval dates. Cover links point to the provider. The app does not archive cover images or acquire text rights.

## Google Books

[Request identification](https://developers.google.com/books/docs/v1/using) requires an API key or OAuth token for public data. Private user access requires OAuth. [Volumes.list](https://developers.google.com/books/docs/v1/reference/volumes/list) allows up to 40 results per request. The adapter requests 12 and maps volume IDs, title, author, identifiers, dates and available descriptive fields. No private library or preview requests are implemented.

[Google API terms](https://developers.google.com/terms) apply project limits and restrict building databases, permanent copies and retention beyond cache headers unless separately permitted. [Books terms](https://developers.google.com/books/terms) restrict charging application users without permission. [Branding rules](https://developers.google.com/books/branding) require attribution and appropriate linking when displaying results. Google data is excluded from the deployed workflow. A project quota, free allowance and billing status were unavailable for verification. No free entitlement was assumed, key created, billing enabled or anonymous probe attempted.

## Accounting

This closure used documentation reads and local tests only. The previous five live Open Library lookups are recorded in [validation](STAGE_03_VALIDATION.md). Google Books and Sarvam received zero API calls from this work. No billing-account audit was performed.
