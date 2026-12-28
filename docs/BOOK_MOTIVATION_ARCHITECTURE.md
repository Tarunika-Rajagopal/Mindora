# M01 | Reading motivation

The authenticated library offers two paths. POST /api/v1/insights/start validates a kind (Title, ISBN, Author, Description or Concept), a value of 1–400 characters and an optional goal up to 200 characters. ISBN checksum validation reuses Stage 3. This transient route gives general encouragement and echoes the selection without creating a library record, looking up a title or calling a provider.

GET /api/v1/library/books/{book}/insights checks ownership and returns policy options, configuration readiness, saved settings, stale status and the current result if valid. POST accepts goal, language (en), optional override, external and consent flags. Omit override to preserve it, send null to clear. A per-book transaction lock serializes generation. A single upsert stores the latest result. Foreign IDs return 404, anonymous requests 401 and invalid fields 422. External failure returns a labeled local result with a limitation.

The response separates potential benefit, practice, same-title encouragement, an original unattributed line, policy fields, source records and uncertainty. English goal terms for studying, leisure and application change the practice suggestion. Other goals are displayed and fall back to the policy recap. No reader history, recommendations, speech or progress tracking. A genre policy describes future learning style without running future modules.

See [evidence](BOOK_INTELLIGENCE_EVIDENCE_POLICY.md), [tests and requirements](STAGE_05_VALIDATION.md) and [evaluation](BOOK_INTELLIGENCE_EVALUATION.md).
