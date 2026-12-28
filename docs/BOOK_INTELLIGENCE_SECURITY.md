# Private local installation | Threat review

| Threat | Surface | Control | Evidence | Remaining risk |
|---|---|---|---|---|
| Cross-user disclosure | Saved book route | Session-derived owner, composite FK and owner-scoped query | test_api 401 and 404, restricted columns | Database role trusted |
| Stale evidence | Saved snapshot | Recompute fingerprint on access | test_api metadata, attachment and deletion | Already open views may be stale |
| Prompt injection | Titles, goals and extracted prose | Normalization, suspicious sequence filtering and only allowlisted signals outbound | test_sources, evaluator and test_api | Regex cannot identify arbitrary adversarial language |
| Unsafe display | Model or manual input | Strict choices and React text nodes | test_provider and Edge | User-supplied labels can mislead |
| Resource abuse | Request and response | Existing 8192-byte JSON guard, field limits, 16 KiB provider response limit | test_api and test_provider | Large stored reports still consume memory |
| Credential exposure | Frontend and logs | Backend-only key, sanitized errors, no prompt logging | check_private.py and caplog | Operator environment remains sensitive |
| Financial abuse | External option | Dual authorization, hold, unique request and shared lock | test_limits, test_provider and Edge | External account activity requires reconciliation |

No absolute safety claim. Original documents retain Stage 4 protections and limitations. Latest goal is stored with the book. Avoid sensitive goals. Billing audit contains pseudonymous IDs without raw source text. See [budget](STAGE_05_API_BUDGET.md) and [validation](STAGE_05_VALIDATION.md).
