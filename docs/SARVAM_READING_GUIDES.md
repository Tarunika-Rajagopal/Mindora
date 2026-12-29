# BIBLION · Sarvam reading guides

## Paid inspection update

The inspection launcher now enables all existing Sarvam adapters together for trusted local users. The shared ceiling covers guides, saved-book genre suggestions, tutor passage selection, speech recognition, synthesis, translation and one-page external OCR. All draw from the same ledger. A live Machine Learning exam guide succeeded with 283 input and 372 output tokens. One credit was reserved against the 10-credit ceiling, independent of the provider's actual invoice. Nine more one-credit reservations were available immediately afterward. The last verified dashboard balance was 1,099.69 before three earlier probes. The inspection used 1,096 as a conservative working estimate. Check the current dashboard before restarting.

Use **Generate with Sarvam · Paid** for reading ideas or a saved title, and **Ask Sarvam · Paid** for questions on an open document. The tutor sends the question and up to three matching passages only after confirmation. Personal notes remain local. If evidence is too weak the tutor can abstain without a request. Speech playback rechecks the passage locally. Grade calculations, progress and scheduling stay local.

Idhu Stage 20 archive-kku apram vandha workspace update. Old archive and learning guide earlier version-a describe pannum. Updated feature Library → Start with a title or concept panel-la irukku.

## Start on Windows

PostgreSQL already running-na adha stop pannaadhe. Existing frontend, API terminals-la Ctrl+C use panni app servers mattum stop pannu. Ingestion worker change illa. If PostgreSQL stopped, root-la `powershell.exe -NoProfile -File tests/postgres.ps1 start` run pannu.

### Backend — paid mode optional

```powershell
Set-Location C:\sarvam
.\.venv\Scripts\python.exe -m backend.insights.serve
```

Indha launcher root .env-la irundhu SARVAM_API_KEY mattum read pannum. Existing shell key irundha adhu priority. Key-a chat, browser, screenshots-la share pannaadhe. Normal uvicorn startup-la GUIDE settings illa-na paid option disabled.

1. Current dashboard balance verify panni enter pannu. Fraction round down aagum.
2. Shared ledger ceiling enter pannu. Earlier reservations, voice, insights, tutor and OCR ellam count aagum. Startup-la ledger reset aagaadhu. Each operation conservative one credit reservation. Actual bill provider dashboard-la verify pannu. Unknown charges release pannaadhe.
3. [Official rates](https://docs.sarvam.ai/api/getting-started/pricing), tax and conversion verify panni one credit request-ku sufficient-na mattum ENABLE type pannu. 450-credit reserve and shared budget caps apply. Limit based on supplied balance, live account sync illa. Trusted local users-ku mattum enable pannu. Authenticated users on this server share that budget. Existing 3 test-call approval future usage-ku permission illa.
4. Paid mode off panna server stop panni normal README backend command use pannu. Startup-la automatic API call illa.

### Frontend

```powershell
Set-Location C:\sarvam\frontend
npm.cmd run build
if ($LASTEXITCODE -eq 0) { .\node_modules\.bin\next.cmd start -H 127.0.0.1 -p 3000 }
```

## Use

http://127.0.0.1:3000/library → Start with a title or concept → Concept → Machine Learning → Prepare for college exams.

- Explore locally free. Machine Learning-ku eight-step exam path. Other local prompts limited.
- Generate with Sarvam · Paid → confirmation. Input type, subject and goal provider-ku pogum. Personal info enter pannaadhe. Title, Author, Description, Concept supported. ISBN-na Search use panni title identify pannu.
- Guide-la genre, intensity, why, sequence, strategy, motivation and first ten minutes varum. Goal and genre choose panna content adapt aagum. Suggestions-ai textbook, syllabus or source-oda verify pannu. Idhu citation-based book answer illa. Guide save aagaadhu. Saved book Why read this book? workflow separate.
- Failed call-na local fallback. Charge possible. Automatic retry illa. Manual paid click again new request. Provider timeout 20 seconds, no redirects, max 768 output tokens. One request ID-ku duplicate reserve block.
- Validated responses show Sarvam-105B. Local reading prompts label-na free fallback. Response validation format check mattum. Facts, spoiler avoidance and educational outcome guarantee illa.

## Verification

Three separately authorized direct provider checks, zero retries. Gothic mystery and printing press history samples passed. Machine Learning initial validation rejected the response. Exact field and token receipt unavailable for that sample. Later local changes to limits and prompt were tested offline only. Two usable samples replayed in Edge. 13 targeted tests passed with mocked transport, ledger and authentication where applicable. Full live database-to-provider flow not repeated. No original archive regenerated.
