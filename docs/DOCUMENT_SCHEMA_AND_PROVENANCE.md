# Document schema and provenance

## Storage and relationships

Revision [0003_documents](../backend/alembic/versions/0003_documents.py) follows 0002_library. [Versioned SQLAlchemy definitions](../backend/ingestion/schema_v1.py) are also registered in Base.metadata. Keep these v1 definitions frozen for later migrations.

- library_books adds the unique pair owner_id and id. documents references that pair through owner and book with cascading deletion. FR-M04-003 preserves the existing UUID and bibliographic snapshot regardless of filename or title mismatch.
- A document UUID doubles as artifact and job identifier. It owns one private BYTEA original, sanitized display name, detected kind, byte count, SHA-256, creation time, attempt, state, start time, issue and version 1 JSONB report. PostgreSQL checks size and SHA-256 and Python rechecks the bytes before parsing. A unique owner, book and checksum triple prevents repeated attachments on one record. The queue index covers state and creation time.
- A single transaction removes the document with all nested evidence. Temporary parsing uses memory. Logical deletion does not erase database backups or WAL. The independent parse_usage ledger intentionally survives file deletion for financial reconciliation. It retains pseudonymous IDs and checksum, with no source text. See [budget](STAGE_04_API_BUDGET.md).

## Version 1 report

The original is distinct from report.metadata, expected count, source_sha256, permission, version, normalization and units. Source metadata can include embedded title, PDF outline or EPUB manifest. Unavailable fields stay absent. The local permission follows from the required upload declaration. A confirmed mismatch records association_confirmed. A report describes supplied content only.

| Locator or field | Meaning |
|---|---|
| index | Zero-based within this original. Validation requires the exact sequence through expected minus one. |
| pdf:N | One-based file page. Optional label comes from the PDF label dictionary. Printed number stays unknown. |
| scan:1 | One photograph in its own document. Additional uploads have independent document IDs. No implied sequence across batches. |
| EPUB location | Package-relative XHTML path and spine chapter ID. Heading anchors and relative references are retained where available. No viewport or printed page inference. |
| evidence | Ordered observations with method, engine, time, raw text, normalized text, blocks and issues. The selected offset identifies the current view. Historical observations remain available after correction. |
| block order | Within an observation, zero-based. The stable locator is document UUID, checksum, version, index, evidence offset and block order. PDF source order and boxes use page coordinates. OCR polygons refer to the processed image dimensions. Provider boxes refer to the one-page rendering. |
| quality | accepted, review or corrected. Warnings include weak text, layout, conflicts, repeated text and blank candidates. Corrected means owner-supplied transcription. Original warnings remain for audit. |

Normalization converts CRLF and CR to LF and applies Unicode NFC. NUL is represented by a replacement character and flagged. Raw means parser output assembled with line separators, not the exact source encoding. The unaltered original remains the authoritative artifact. Code whitespace stays intact where the parser preserved it. No table cells, formula interpretation, visual captions or missing passages are generated.

Metadata-only, partial content, unavailable, failed and unverified mapping remain distinct. Complete means all supplied locations passed or received a correction. It does not certify full-book coverage, printed pagination or reading position. User notes, reading progress and semantic processing remain outside this stage.
