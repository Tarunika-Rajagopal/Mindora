# Stage 4 security verification

Private local installation only. See [document tests](../tests/test_documents.py), [provider tests](../tests/test_parse.py), [browser tests](../frontend/document-check.mjs) and [identity tests](../tests/test_identity.py). These tests do not constitute Stage 19 security certification.

| Threat | Implemented control | Evidence and residual risk |
|---|---|---|
| Upload exhaustion | 5 MiB file, 5308416-byte multipart request, two upload slots, 45-second request guard, 20 documents per owner and 1 GiB minimum local free disk | test_reject_file and test_attachment. Bounded in-memory parsing still precedes endpoint ownership checks. No distributed admission control. |
| Expensive processing | 32 PDF pages or spine items, 12 MP photos, 6000-pixel edge, PDF 3000-point sides and 4 million square points, 80 images and 24 MP embedded per page | test_damaged. Two child slots per process, 25-second inspection and 120-second extraction timeout. Sampled 1200 MiB RSS guard can overshoot. Child processes share OS privileges. |
| Traversal or overwrite | Display names sanitized, no user-supplied storage paths, generated IDs and insert-only originals | test_reject_file, test_attachment and checksum constraint. Originals persist in private PostgreSQL. |
| Archive expansion, links and encryption | ZIP reads in memory, restricted compression methods, no symlinks, absolute paths, parent traversal, encrypted entries or duplicate names. CRC check, 256 entries, 16 MB total, 5 MB each, 100x expansion with 4096-byte allowance | test_archive and test_damaged. Restrictive rules can reject legitimate complex books. |
| XML and HTML | Defused XML, no DTD, bounded section trees, script and active tags skipped, no fetched references | test_reflow. Supports a conservative XHTML subset. |
| Extraction output injection | React renders strings as text. No HTML injection, macro execution, instruction interpreter or data-driven URL calls | test_reflow and documents.tsx review. Downloaded original is still untrusted. |
| Cross-user and storage access | Session owner plus library composite FK, document filters, no content cache, private binary download and no ledger endpoint | test_attachment exercises two users, forged FK, original, status, action and deletion. Runtime SQL role is trusted. No database row-level security or application-level encryption claimed. |
| Unauthorized disclosure | Local permission separate from one-location consent, account policy and spending gate | test_budget and document-check. No credentials provided. Never enable for a shared untrusted environment. |
| Credential leakage and logging | Restricted child environment, server-only header, safe public errors, no raw provider errors or source text in application logs | test_contract, test_attachment and check_private.py. Disable access logs as in README. Third-party infrastructure is outside this audit. |
| Unbounded usage | Seven-call ceiling, fixed destination, single-page rendering, deadlines and disabled paid defaults | test_uncertain and test_budget. HTTP timeouts are per operation. |
| Duplicate submissions | Durable checksum-scoped operation, idempotency key and no automatic paid retry | test_contract and test_uncertain. Unknown ID requires operator review. |
| Reservation races | Transaction advisory lock, outstanding liability counted until confirmed | Concurrent test_budget last-credit contest. Applies within one ledger only. |
| Database escalation | Runtime table and column grants restrict original updates, ledger deletion, truncation and DDL | test_runtime_permissions, test_attachment and observed grants. Migration credentials are separate. |
| Deletion and stale jobs | Original and evidence share one row. Late worker write checks current state and attempt | test_attachment. Recovery concerns logical records. Backups, WAL and already transmitted data have separate retention. |

Additional limits include 1500 blocks per observation, 100000 text characters per observation and 4 million serialized characters for initial extraction. Evidence exceeding bounds fails visibly. No antivirus, malware guarantee, complete OS isolation or general DRM detection is provided. Treat even an accepted original as potentially unsafe. PyMuPDF and image codecs process hostile binary inputs. Keep libraries patched and do not expose the local servers publicly.
