# Sarvam Akshar | Document AI Parse

Official documentation reviewed 2026-12-27. The [overview](https://docs.sarvam.ai/doc-ai/parse/overview) describes Sarvam Vision for English and 22 Indian languages. This describes provider capabilities only. The [status page](https://status.sarvam.ai/) reported operational during lookup. No credential, entitlement or service availability was tested.

## Verified request contract

[Core concepts](https://docs.sarvam.ai/doc-ai/getting-started/concepts) and [configuration](https://docs.sarvam.ai/doc-ai/parse/configuration) describe multipart submission to https://api.sarvam.ai/doc-ai/v1/job/parse. The backend sends api-subscription-key, a stable Idempotency-Key, file and output_format=json. Direct submission combines upload, creation and start. The alternative upload-ID route is unnecessary here. Parse supports HTML, Markdown and JSON. The adapter uses one rendered PDF page only. No EPUB, remote link, full multi-page original or unrelated metadata is transmitted. Language is omitted for provider default behavior. English-specific tuning remains unverified.

[Response format](https://docs.sarvam.ai/doc-ai/parse/response-format) documents job_id and GET /doc-ai/v1/job/{job_id}/status followed by /results. Poll pending or running. Only completed advances to JSON retrieval. Reject partial, failed, rejected or unknown states. Require one document and page 1, ordered nonempty blocks, bounded coordinates and one-to-one mapping to the selected source index. The provider evidence remains reviewable. No download URL or ZIP is needed.

[Troubleshooting](https://docs.sarvam.ai/doc-ai/resources/troubleshooting) documents idempotency replay, 409 conflicts and retryability. BIBLION never automatically retries submission. Authentication failures, quota errors, 429, timeouts, malformed output and uncertain requests retain the reservation. A known job can resume bounded polling on renewed consent. Status and results are separate requests. See [budget controls](STAGE_04_API_BUDGET.md).

## Privacy and limits

[Retention guidance](https://docs.sarvam.ai/doc-ai/resources/data-retention) reports 45 days by default with contract-dependent enterprise options. The response-format guide separately mentions 8 days. Account-specific retention remains unresolved. Do not assume early deletion, zero retention, or a right to send private pages. Confirm the applicable terms before any live use. The UI discloses both figures.

[Published limits](https://docs.sarvam.ai/api/getting-started/rate-limits) list 20 pages per request and 200 Parse submissions per minute on pay-as-you-go. The concepts guide suggests presigned upload for large files around 100 MiB. A definitive direct API byte cap and complete format matrix were not established. This implementation accepts a rendered PDF under 5 MiB for transmission. [Pricing](https://docs.sarvam.ai/doc-ai/resources/pricing) lists INR 0.50 per page before GST for pay-as-you-go.

## Verification boundary

[Contract tests](../tests/test_parse.py) use HTTPX MockTransport with synthetic keys and a disposable PostgreSQL ledger. The real browser checks consent cancellation and disabled spending. No live job or billing test occurred. Neither the frozen Stage 4 gate nor S4-41 mandates a paid call. No general-purpose provider gateway was created.
