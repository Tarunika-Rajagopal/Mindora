# Stage 6 | Security and verification

| Threat | Control | Evidence | Residual risk |
|---|---|---|---|
| Foreign plans, constraints and history | Session owner on all queries, opaque version UUIDs | test_api verifies 401, 404, empty foreign history and denied revision | Trusted runtime role, no row-level security claim |
| Foreign book or source | Existing owner and composite book keys, source association | test_api, test_sources and migration constraints | PostgreSQL administrators trusted |
| Forged schedule or stale signature | No client slots accepted, server recomputes, validates and checks HMAC over reader, normalized inputs, result and expiry | test_api expiration, modified week and changed override | Process-local key requires new preview after restart |
| Concurrent replacements | Reader transaction advisory lock and unique owner/sequence and owner/predecessor | test_api concurrent 201 and 409 | Simultaneous metadata edits outside the planner may require a subsequent review |
| Duplicate journeys | One latest version, unique version/book, required active and paused membership | test_api duplicate and omission rejection | Completed titles may later be selected again |
| Resource abuse | 8192 request bytes, eight books, 366 days, 2928 slots, 40 exceptions, 2 calculations per process, 5000 search expansions | test_invalid_plan, test_unresolved and maximum dimensions evaluation | Existing report resolution can dominate runtime. No distributed throttle |
| Invalid timezone or duration | IANA checks and strict bounded integer inputs | test_invalid_goal, test_calendar | User may select the wrong valid zone |
| CSRF, expired or revoked login | Existing origin and X-Biblion-Request checks, Principal dependency | Existing identity suite and real logout 401 | Session security depends on installation |
| Disclosure | Same-origin JSON, no planner provider calls, React text rendering, private screenshots | Edge, check_private.py, ledger counts | Browser, database and backups contain private plans |
| Transaction failure | Atomic append only, restricted grants and owner-qualified FK | test_api deliberately aborts second insert and verifies unchanged sequence | Operational backup policy outside scope |

The validator cannot guarantee truthful reader reports. A schedule is an estimate. See [validation](STAGE_06_VALIDATION.md).
