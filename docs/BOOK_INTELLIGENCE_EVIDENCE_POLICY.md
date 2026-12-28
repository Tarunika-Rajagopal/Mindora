# Evidence and provenance v1

Identity comes from the authenticated owner and saved UUID. The Stage 3 snapshot supplies categories and description, with reader and Open Library origin distinguished. Provider metadata is evidence of a label, never independent proof of truth. Conflicts from the retained snapshot take priority over classification. The service does not fetch additional editions.

Stage 4 rows must belong to the same owner and book and carry local permission, matching source digest and v1 report, expected unique locations, selected evidence and complete or review job status. The immutable original digest is enforced by PostgreSQL. Match ordered PDF/photo anchors and EPUB spine manifest paths. Use only accepted clean native, EPUB or OCR evidence or a selected owner correction. Do not infer from pending identity confirmation, failed jobs, unresolved warnings, provider-only observations, blank text, duplicate text or suspicious instructions. Original extraction history remains in documents.

Only the first 3,000 normalized characters per eligible unit inform matching. Persist source codes, trust, reference, version and content fingerprint without copying extracted text. Codes are local to the snapshot. Reviewers can inspect the referenced file and location in Stage 4. Metadata, source, owner, book and algorithm versions determine the fingerprint. Settings separately match language, goal, override and mode. The only enabled model identifier is allowlisted. Changing model support requires a version bump. Reopening revalidates before returning the snapshot. The UI can retain previously rendered data until reopened. No cross-reader cache.

See [architecture](BOOK_MOTIVATION_ARCHITECTURE.md) and test_sources and test_api in [validation](STAGE_05_VALIDATION.md).
