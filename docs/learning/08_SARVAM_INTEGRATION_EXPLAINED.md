# Sarvam AI — paid request eppo pogum?

API key file-la irukkaradhu mattum live permission illa. App process settings read pannum. .env automatic-aa read pannaadhu. Provider disabled-na local paths use pannu. Indha guide exercise-ku **0 paid requests, 0 credits**. Munnadi irundha two-call approval mudinjiduchu.

|Feature and source|Trigger and outgoing data|Model / endpoint|Response check|Fallback / evidence|
|---|---|---|---|---|
|Genre · insights/api.py, insights/provider.py|Review external option, explicit consent + gates. Allowed genre labels and source codes|sarvam-105b · /v2/chat/completions|Strict JSON Choice. Allowed genre and source, compare/explain prompt only|Generate motivation local. Full live integration prove pannala|
|Tutor · tutor.py external_pick|Backend external + consent. Question and limited evidence text/source IDs. Regular Ask question UI external flag set pannaadhu|sarvam-105b · /v1/chat/completions in code|Pick schema, exact source sentence, unsafe check. uncertain-na accept pannaadhu|Local extractive path. Runtime v1 compatibility live verify pannala|
|Voice and quiz · speech.py transcribe, voice.py listen|Transcribe clip illa Oral response WAV upload confirm pannina mono clip + spoken language/mode|saaras:v4 · /speech-to-text|WAV format bounds, transcript review, quiz submit confirmation|Type answer. Stage 10 synthetic live samples, Stage 20 replay|
|Translation · voice.py translate|Suggest translation, permission, edited transcript + language pair. Mixed mode-la button disabled|sarvam-translate:v1 · /translate|translated_text suggestion review → Use reviewed translation|Manual question. Historical one live example|
|Spoken reply · voice.py playback, speech.py speak|Prepare speech consent. Rechecked cited answer, language and voice|bulbul:v4-flash · /text-to-speech|Citation validate, audio decode, browser playback|Read text. Historical three live calls. Recovery device speech separate|
|One-page external OCR · ingestion/akshar.py|Eligible page-la Consider external OCR → Authorize one page + confirm. Single rendered page only|Document AI Parse · /doc-ai/v1/job/ base, submit/status/output|Completed one-page nonpartial payload, extraction checks|Local RapidOCR / manual review. Mock only|

## Privacy and cost

1. Permission illa-na send pannaadhe. Book rights and external disclosure rendu separate decisions. Open Library search Sarvam illa. Adhukkum search terms veliya pogum.
2. insights/provider.py config, blocked, reserve-la enabled, disclosure, spend, verified conversion, model, timeout, retries, maximum cost and remaining budget check. Bound-na request-ku maximum reserve. 450-credit reserve-ku keezha authorization illa. Exact live balance app guess pannaadhu.
3. insight_usage and parse_usage-la reservation and confirmed cost account pannum. Timeout-na charge aagala-nu assume panna koodaadhu. OCR unresolved-na auto resubmit illa. HTTP failure, invalid payload, insufficient funds-na text/local route choose pannu.
4. STT-na audio → transcript. TTS-na text → audio. Local quiz file select pannumbodhu paid confirmation varalaam. Practice audio file browser playback and typed transcript. Indha rendu different.
5. Stage 10-la 3 STT, 3 TTS, 1 translation. Tamil synthetic sample-la 3 reference words-ku 3 edits. Mixed-la 3-ku 2. Meaning thappa maaralaam. Stage 20-la separate original sentence probes rendu, valid grounded answer and unsupported null. 141 input + 26 output tokens. Historical pretax estimate INR 0.00206, billed credits theriyala. Live calls ippo repeat pannala.

[Recorded API evidence](../FINAL_SARVAM_VERIFICATION.md) · [Cost reconciliation](../FINAL_API_EXPENDITURE.md). Provider URL versions repository snapshot. Current provider support independently retest pannala.
