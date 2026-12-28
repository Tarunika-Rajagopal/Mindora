# Reading data controls

| Threat | Control | Executed evidence | Residual exposure |
|---|---|---|---|
| Guess another user's UUID | Session and owner/book/document queries on each operation | test_reader_session, test_reader, test_events and test_replan reject with 401 or 404 | Compromised signed-in device |
| Tamper with stored content | Check SHA-256 and extraction identity against original bytes | test_bad_storage and stale stamp in test_reader | Privileged database replacement of both values |
| Active PDF or excessive rendering | Bounded inspection and raster-only output, no annotations or original file delivery | evaluate_reading rejects malformed and encrypted samples, test_reader rejects Range with 416 | Native parser vulnerabilities, sampled resource limits |
| Active EPUB markup | Ingestion archive limits and safe XML extraction, escaped original text blocks | evaluate_reading verifies spine and excludes hidden script, Edge displays passages | Limited typography, no active or remote assets |
| Stale or replayed state | Required revision, unique IDs, atomic owner lock and compensating withdrawal | test_reader races positions, test_events races claims and exercises rollback | New UUID can report another session, unique coverage still merged |
| Privilege escalation | Composite owner references and limited column grants | test_events checks invalid inserts, denied event mutation and denied owner update | App role is trusted to filter queries |
| Cache or secret leakage | no-store, private database, ignored local fixtures, no provider keys or public file links | test_reader headers, tests/check_private.py and git check-ignore | Screen captures and same-origin scripts can see rendered material. Uncertain event submissions persist in tab session storage until retry, discard or tab closure |

Use the existing local deployment boundary, session protections and same-origin mutation headers. Activity signals and manual page equivalences are reader assertions. They cannot establish identity of a printed copy, attention or comprehension. No penetration-test or universal file safety claim.
