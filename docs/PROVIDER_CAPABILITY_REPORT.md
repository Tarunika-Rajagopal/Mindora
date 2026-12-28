# Sarvam capability review · 2026-12-26

Public documentation only. No API session, user file, private key, provider SDK or model was used. The process had no SARVAM_API_KEY and there was no existing .env. Authentication and access remain untested. Use a private backend-only api-subscription-key header over HTTPS to api.sarvam.ai. Explicitly select the approved model. Do not fall back to provider defaults or substitute a different model without owner approval.

## Published contracts

Prices below use the public pay-as-you-go column in INR before GST. Limits are published examples for that plan, not verified account limits. See [pricing](https://docs.sarvam.ai/api/getting-started/pricing) and [rate limits](https://docs.sarvam.ai/api/getting-started/rate-limits). Requests are POST unless indicated. Recheck prices, access and limits before spending.

| Service and stage | Request → result | Language and transport | Billing and reference limits |
|---|---|---|---|
| [Sarvam 105B](https://docs.sarvam.ai/api-reference/chat/chat-completions-v2), 5 motivation, 9 tutoring, 11 assessments, 15 recaps | /v2/chat/completions JSON model sarvam-105b plus messages → choices and token usage | [English and ten Indian languages, including mixed input](https://docs.sarvam.ai/api/token-factory/models/sarvam-105b). JSON or SSE. Benchmark Tamil before reliance. | ₹10 input, ₹0.25 cached input, ₹25 output per million tokens. Reasoning counts as output. Introductory through 2026. 60 requests/min. |
| [Saaras speech recognition](https://docs.sarvam.ai/api-reference/speech-to-text/transcribe), 10 | /speech-to-text multipart audio with saaras:v4 → JSON transcript and language | Tamil and English, code-mixed transcription to evaluate. [Realtime WebSocket](https://docs.sarvam.ai/api-reference/speech-to-text/transcribe/realtime/ws) and separate batch options. | ₹0.49/minute billed per second for standard transcription. REST up to 30 seconds, 150 requests/min. |
| [Bulbul speech synthesis](https://docs.sarvam.ai/api-reference/text-to-speech/convert), optional 5, 10, 15 | /text-to-speech JSON text, bulbul:v4-flash, compatible speaker and language → JSON base64 audio | ta-IN, en-IN and mixed text. Separate [HTTP stream](https://docs.sarvam.ai/api-reference/text-to-speech/convert-stream) and [WebSocket](https://docs.sarvam.ai/api-reference/text-to-speech/stream). | ₹2/1,000 characters. REST 1–2,500 characters, 150 requests/min. |
| [Document AI Parse](https://docs.sarvam.ai/doc-ai/parse/overview), 4 | /doc-ai/v1/job/parse multipart authorized file, language and format → job ID, poll status, retrieve HTML, Markdown or JSON. Sarvam Vision underlies Parse, no separate model ID required by the [quickstart](https://docs.sarvam.ai/doc-ai/getting-started/quickstart-api). | English and 22 Indian languages. Asynchronous, no token stream. | ₹0.50/page, 20 pages/request and 200 submissions/min. |
| [Sarvam Translate](https://docs.sarvam.ai/api-reference/text/translate-text), 9–10 | /translate JSON sarvam-translate:v1, input and source/target language codes → translated_text JSON | Includes Tamil and English. Short text REST, no streaming documented here. | ₹2/1,000 characters, up to 2,000 characters per request and 60 requests/min. |

[Samvaad Voice Agents](https://docs.sarvam.ai/voice-agents/llms.txt) is an optional calling platform, separate from web tutoring. No mandatory agent model or phone integration selected. [Provider overview](https://docs.sarvam.ai/llms.txt) advertises from ₹3/minute. Exact telephony terms, credentials, supported languages, limits and availability would require separate verification if selected in Stage 10.

## Failure and data policy for future work

- Missing key disables remote operations. Invalid key or authentication/permission denial stops retries. Show a configuration message without credentials. Correct validation errors, unsupported languages and unsupported models before resubmission. No automatic model switch.
- Distinguish 429 throttling from 402 quota or insufficient balance. Respect Retry-After and bounded retries only within authorization. Halt spending on exhaustion. Treat timeouts and outages as uncertain charges, reconcile before replay. Reject malformed JSON, unexpected fields or shapes, missing evidence and invalid audio without state changes.
- Preserve reading records independent of AI. Offer local tracking, manual input or available text alternatives. Confirm uncertain transcripts before writes. Send only consented audio, selected permitted passages or necessary pages after local extraction fails. Avoid unrelated history, redact logs and check retention and processing terms before private uploads. Validate translations against original citations. Never stream unvalidated spoilers to readers.
- Approval must precede paid tests. Verify tariffs and credit conversion, bound worst-case units including retries, reserve within the approved limit and log sanitized actual usage. Gateway implementation remains at Stage 18.

## Usage

Account balance, plan, conversion to credits, entitlements, quotas and live connectivity UNVERIFIED. Reported 1,100 credits, proposed cap 650, protected 450, shared 0–3 ceiling 20. Stage 0 reported zero. Stage 1 approved limit 0. Calls, input/output tokens, audio seconds, characters, pages, failures, retries and credits consumed all zero. Proposed remaining group allowance 20, not spending permission. No live smoke test authorized.

## Stage 4 recheck

The [Akshar integration report](SARVAM_AKSHAR_INTEGRATION.md) supersedes the earlier Parse planning row. Direct multipart submission starts the job. Structured JSON is available through results. Separate upload and start calls are unnecessary for this implementation. Live access remains unverified and disabled. See [financial controls](STAGE_04_API_BUDGET.md).

## Stage 5 | Book intelligence

The [Stage 5 adapter](SARVAM_LLM_INTEGRATION.md) uses a constrained V2 selection. Fixture verification only. No live or billing confirmation. Paid processing stays disabled.
