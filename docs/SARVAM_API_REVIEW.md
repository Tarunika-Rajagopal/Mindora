# BIBLION · Sarvam API review

## Key and account

Current backend-la SARVAM_API_KEY already configured. Key-a chat-la paste panna vendaam. Screenshot-la Free plan label irukku. Actual balance, pricing tier, paid invoices and organisation limits indha screenshot-la illa. Billing and Usage pages-la check pannalaam. Authenticated Chrome session access kidaikkala. Public Indus links login-ku redirect aachu. Subscription change pannala.

## Endha API edhukku?

|Feature|Decision|Verification|
|---|---|---|
|Sarvam-105B|Title / topic and goal → reading guide. Tutor-la eligible source sentence select pannum.|ML guide live check previous run-la pass. Tutor evidence checks separate.|
|EmbeddingGemma 2|Reader choose pannina two or three eligible passages and question ore embeddings request-la compare pannum.|New code. Mock transport, malformed response and scope checks tested. Live accuracy unknown.|
|Saaras v4, Bulbul v4 Flash, translation|Voice transcript, spoken answer, reviewed translation. Transcript verify pannitu mattum use pannu.|Historical samples and replay. Tamil reliability limitations irukku.|
|Document AI Parse|Review-needed scanned page-ku consent-oda one-page OCR.|Existing adapter, mock evidence. External OCR text automatic tutor evidence illa.|
|Extract, Classify, Split, document translation|Field extraction, mixed bundles, whole-document translation use case vandha consider pannalaam.|BIBLION-la enable pannala.|
|Cowork, MCP and Voice Agents|Independent work automation, tool connections and phone deployment. Browser reading flow-ku dependency illa.|No extra key, phone number, agent deployment or subscription requested.|

## Reader controls

1. Library → My books → Reading & progress → Read [file]. Rendu relevant native PDF pages illa EPUB sections confirm pannu. Saved position relevant units-kku apram irukkanum.
2. Ask about this book → Evidence → Open document · read portions. Book question type pannu.
3. Ask question local MiniLM and BM25 use pannum. Ask Sarvam · Paid existing chat model use pannum. Rank passages · Paid EmbeddingGemma 2 use pannum. Oru action-ku oru mode dhaan.
4. Example synthetic practice text-la two passages about water irundha “What do roots require?” try pannalaam. Local evidence threshold pass aana matches mattum consider pannum. One match-na paid ranking skip. Zero matches-na abstain. API failure, duplicate reservation or invalid result-na local ordering use pannum. Local fallback vandhaalum submitted request-ku charge possible.
5. Open citation click panni original passage verify pannu. Paid selection-ku quote match irukkanum. Ranking path new facts create pannaadhu. No direct personal-note transmission through the ranking action. Reader-approved content mattum use pannu.

## Verification

Five synthetic documents, 50 positive probes and 20 negative probes. Same installed MiniLM, warmed up before measurement. Each question tested first uncached then with reader/document-scoped caching, including first lookups. Median local retrieval 67.4 ms versus 8.4 ms. Top hit unchanged on all 70 cases. Correct targets 45/50, negative abstentions 20/20 in both runs. Timing excludes HTTP, corpus construction, database access and paid ranking. This is a small single-machine result. No claim of improved semantic accuracy. Reproduce with python -m tests.benchmark_passages.

The process retains up to 512 passage vectors. Reuse expires after five minutes and expired entries are evicted on later requests. Only hashes, scope and vectors are cached. A lookup rebuilds the authorized candidate list. It never searches a global vector store. Questions and private notebook entries bypass the vector cache.

The shared local ledger ceiling remains 10 credits including earlier reservations. This is an application limit, not a dashboard balance. Each paid operation reserves one credit. No automatic retries. See [startup instructions](SARVAM_READING_GUIDES.md).

## Official references

[API catalogue](https://docs.sarvam.ai/) · [Embeddings API and prefixes](https://docs.sarvam.ai/api/token-factory/embeddings-api) · [Chat completions](https://docs.sarvam.ai/api-reference/chat/chat-completions) · [Document AI](https://docs.sarvam.ai/doc-ai/getting-started/overview) · [Pricing](https://docs.sarvam.ai/api/getting-started/pricing)
