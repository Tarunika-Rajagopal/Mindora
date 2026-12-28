# Provider review • Stage 20

The owner approved only two nonprivate sarvam-105b requests up to ₹1 including taxes. The starting balance was confirmed by the owner at 1,099.69 credits. Approval exhausted by request count. No reusable paid credentials, smoke runner or general permission are included.

Both [chat requests](https://docs.sarvam.ai/api-reference/chat/chat-completions-v2.md) used the project transport and a dedicated exclusive two-entry local receipt file, outside the runtime UI and production ledger. Runtime spending stayed disabled. Input was a short original sentence, “The ferry stops at Willow Pier.” with ID E1, a JSON-only instruction and one question. The offline alternative is a validated source selector with an evidence gap. Temperature 0, low reasoning, max_tokens 192, response_format json_object, no redirects, no retries, 15 s network timeout. Stop on non-200, exception or unexpected usage. The proposed two-call estimate used 1,000 input and 192 output tokens per request, ₹0.0296 before taxes and rounding. No escalation to other operations.

| Local receipt prefix | Test and condition | HTTP | Input / output tokens | ms | Exact JSON comparison |
|---|---|---|---|---:|---|
| e3ff18d2 | Where does the ferry stop? Require Willow Pier and E1 |200|71 / 15|985|PASS|
| b7e34ef0 | Who built the ferry? Require null answer and citation |200|70 / 11|819|PASS|

This verifies two isolated provider outputs. No full runtime LLM workflow, general grounding guarantee, model security claim or live adversarial benchmark. Malformed choices, unsupported labels, ownership, budget and future-context denials remain locally tested. Current speech, translation and document quality were not re-tested live.

## Integration reference

Base https://api.sarvam.ai with api-subscription-key server header. [Official model index](https://docs.sarvam.ai/llms.txt), [PAYG limits](https://docs.sarvam.ai/api/getting-started/rate-limits.md), [error guidance](https://docs.sarvam.ai/api/getting-started/errors-troubleshooting.md) and [prices](https://docs.sarvam.ai/api/getting-started/pricing). Limits depend on plan and account. No promise of a fixed service latency.

| API POST path | Model and schema | Published PAYG limit and pretax price | Verification |
|---|---|---|---|
| /v2/chat/completions | sarvam-105b, messages to choices[].message.content and usage | 60/min, ₹10 input and ₹25 output per million uncached tokens | Two live cases |
| [/speech-to-text](https://docs.sarvam.ai/api-reference/speech-to-text/transcribe.md) | saaras:v4, multipart WAV, language and transcribe or codemix to transcript |150/min, ₹0.49/minute|Stage 10 live, now replay|
| [/text-to-speech](https://docs.sarvam.ai/api-reference/text-to-speech/convert.md) | bulbul:v4-flash, text and target_language_code to audios[] |150/min, ₹2/1,000 characters|Stage 10 live, now replay|
| [/translate](https://docs.sarvam.ai/api-reference/text/translate-text.md) | sarvam-translate:v1, input, source and target language codes to translated_text |60/min, ₹2/1,000 characters|Stage 10 live, now replay|
| [/doc-ai/v1/job/parse](https://docs.sarvam.ai/doc-ai/getting-started/quickstart-api.md) | Document AI Parse, submitted file to job_id then status and output. No guessed chat model |200 submissions/min, ₹0.50/page|Mock only|

Reader modes use English and Tamil with mixed STT. See SARVAM_STT_INTEGRATION.md, SARVAM_TTS_INTEGRATION.md and SARVAM_AKSHAR_INTEGRATION.md for payloads. Authentication failure, quota or rate limits stop the live check. Handle non-2xx before parsing structured error messages, discard raw payloads and reject malformed successes. Local transport bounds timeouts at 20 s per phase. No universal provider-mandated timeout assumed.

## Tamil evidence

Rechecked three original nonprivate synthetic transcriptions against STAGE_10_EVALUATION.md. Casefold, strip surrounding whitespace and terminal question mark. Levenshtein words split on whitespace. Characters include spaces and Unicode code points, not graphemes. English 0/5 words and 0/25 characters. Tamil 3/3 and 10/23. Mixed 2/3 and 15/21. Pooled 5/11 and 25/69. Tamil lost the water term and meaning. Mixed retained Water but transliterated Tamil. Editing and explicit confirmation are necessary. Replay tests preview, correction and fallback. Natural voices, longer readings, native ratings and current accuracy remain unevaluated. No improvement claimed.
