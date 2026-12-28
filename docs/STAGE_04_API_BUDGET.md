# Stage 4 | Spending controls and usage

## Account boundary

The [frozen credit plan](../PROJECT_SCOPE.md) reports 1100 project credits, a 650 development ceiling and a protected 450 reserve. The 90-credit ceiling is shared across Stages 4-6. No independent Stage 4 allowance was recorded. Earlier consumption was reported as zero. The actual account balance, credit conversion, tax treatment, subscription and available group funds are unknown. No key was configured in the process. No paid call was authorized.

[Parse pricing](https://docs.sarvam.ai/doc-ai/resources/pricing) on 2026-12-27 was INR 0.50 per page before GST on pay-as-you-go. This is a price in currency. Project credits cannot be inferred from it. All unknown financial inputs default to zero available. Paid execution is disabled in [.env.example](../.env.example).

## Enforcement

- An authenticated owner must choose a specific review location and explicitly consent. The server renders one page to an image-only PDF. No EPUB transmission. Only an operator with documented project-owner authorization may set the backend spending flag to explicitly-approved. Never configure a real key in tests.
- [Policy](../backend/ingestion/akshar.py) requires a key, separate stage cap, group and development headroom, verified balance, and conservative whole-credit upper bound per page covering all costs. The operator must verify the conversion and current account terms outside this system. Values are ledger-baseline amounts excluding unrelated expenditure, with this ledger counted once. Refresh or disable when circumstances change. Do not run multiple independent spending databases against one allocation.
- A PostgreSQL transaction advisory lock serializes reservations. Add confirmed amounts or outstanding bounds to the proposed bound. The result must fit the minimum of the authorized stage amount, 90, remaining group allocation, 650, remaining development allocation and verified balance less 450. Unknown or insufficient headroom blocks dispatch. There is no reserve override.
- parse_usage stores operation UUID, owner, document UUID, checksum, zero-based location, provider, creation time, estimated paise, reserved credits, nullable confirmed credits, state, provider job ID and ordered call kinds. Each row represents one page, one batch and zero submission retries. A request slot is recorded before dispatch, conservatively counting uncertain network delivery. No API key or text is included.
- One combined submit/upload/start, at most five polls spaced five seconds apart and one results GET. Seven request slots total. Eight-second HTTP timeouts and elapsed deadline checks at 60 seconds. No automatic retries. A repeated owner/checksum/location cannot create another charge. A known job can consume remaining poll slots after renewed authorization. An interrupted reservation without a job ID requires manual investigation.
- Received results do not settle billing. Unknown and reserved amounts remain held. After provider statement verification, operator-only reconcile records confirmed cost on a received or unknown row. Released amount equals reserved minus confirmed. A discrepancy above the bound requires stopping spending and administrative review. Never infer a refund from a timeout. Ledger retention prevents deletion and reupload from bypassing uncertain charges.

## Usage for this certification

| Operation | Actual live usage |
|---|---|
| Parse jobs, uploads and starts | 0 each |
| Polls, results, downloads, retries | 0 each |
| External pages | 0 |
| Estimated external cost for calls made | INR 0 |
| Live outstanding reservations and ambiguous submissions | 0 rows in dev and test |
| Confirmed provider invoice and account credit debit | Unverified, no billing statement accessed |
| Local evaluation | 12 source fixtures, 16 locations, 5 local OCR locations |
| Final Edge ingestion run | Two local jobs, one OCR location, one deliberately over-limit failure |
| Final pytest | One local attachment worker job, three OCR locations in direct extraction tests. Provider fixtures use fake transport and disposable financial entries. |

Counts are by final verification scope. Earlier local development reruns are excluded. The test database went from five documents to seven after Edge verification (three complete, three failed and one in review). The latest run added one completed and one deliberately failed document. A separate EXIF comparison used two additional local OCR passes on one generated image. No development documents were present. No authorized or unauthorized paid API calls were made. The protected reserve was untouched by these workflows. No assertion about unrelated account activity is possible.

## Optional smoke proposal, not executed

Use only the generated two-column page, whose local reading order differed from the reference. One rendered page, one job, 3-7 requests, zero retries. Expected published price INR 0.50 before GST. Current permitted spend is zero. The maximum financial liability in project credits cannot be established now. No credential or external disclosure approval is available. Confirm account retention, verified balance, total charge ceiling including tax and group headroom before requesting separate explicit project-owner authorization for that one page and maximum amount. Do not execute while these prerequisites are absent.
