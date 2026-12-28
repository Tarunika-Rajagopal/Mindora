# Financial control | Stage 5

The reported plan is 1,100 credits with 650 development and 450 protected. Stages 4–6 share 90. No independent Stage 5 spending grant. Defaults authorize zero. No live calls, external pages, retries or transmitted content. Incremental estimated cost INR 0. Balance, conversion and actual invoice unverified.

[Provider code](../backend/insights/provider.py) requires positive whole-credit stage and request limits, a verified conservative upper bound, group and development headroom and balance beyond 450. The operator must account for other activity and taxes. The submitted byte count plus a framing allowance is a planning estimate only. Provider tokenization is unverified. Unknown maximum liability prohibits authorization.

Both Parse and insights acquire PostgreSQL advisory lock -404 and conservatively count both ledgers. The unique fingerprint prevents resubmission. The owner, book, operation, model, byte estimate, output cap, credit hold, request UUID, timestamp and response usage or failure are separate from content. Only an unsent reservation can be released. Submitted uncertain requests remain held. Received results still await independent invoice reconciliation. Confirmed amounts require privileged financial review. No end-user settlement API. The audit survives source deletion. Production account-wide consistency across independent installations is unverified.

[Published introductory pricing](https://docs.sarvam.ai/api/getting-started/pricing) lists INR 10 per million uncached input tokens and INR 25 per million output tokens through 2026. Proposed smoke only after renewed authorization and verified retention, pricing, conversion, input tokenization and balance. One synthetic Science / E1 selection with sarvam-105b, at most 2,048 input and 128 output tokens, zero retries. Conditional maximum INR 0.02368 before tax. No verified credit equivalent. Require a supported selection, stop reason, usage, redacted ledger and invoice check. No execution now.

See [test_limits and test_provider](../tests/test_insights.py) and [results](STAGE_05_VALIDATION.md).
