# Recognition

[REST documentation](https://docs.sarvam.ai/api-reference/speech-to-text/transcribe) specifies multipart POST /speech-to-text, saaras:v4, up to 30 seconds and formats including WAV, WebM and MP3. Browser decoding normalizes short mono files to PCM WAV. Python requires mono 16-bit PCM, at most 15 seconds and 1.5 MB, verifies sample count and removes extra chunks. English and Tamil use en-IN and ta-IN. Mixed uses codemix. Only bounded printable transcripts are proposed. Never write based on a raw recognition response.

REST suits discrete questions. No streaming or continuous listening. HTTPX uses a 20 s timeout, no retries or redirects. A failure retains the reservation for review. [Rate limits](https://docs.sarvam.ai/api/getting-started/rate-limits) are account-wide, plan-dependent and separate from the project cap. Pay-as-you-go REST recognition publishes 150 requests per minute. The three smoke requests used synthetic eSpeak NG output only.
