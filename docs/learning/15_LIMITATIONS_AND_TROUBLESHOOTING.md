# Problem vandha enna seyyanum?

**Safe first step** — Oru action save aachaa theriyala-na adhe data thirumba create panna mun current state refresh pannu. Credentials, cookie, local configuration illa personal exports screenshot share pannaadhe. Un database delete, downgrade, reset panna thevai illa.

|Symptom|Likely cause|First check and safe fix|
|---|---|---|
|Site open aagala|Frontend stop / address wrong|http://127.0.0.1:3000 use pannu. [README](../../README.md) Run the application section paaru|
|Checking your session / service unreachable|API or database down|http://127.0.0.1:8000/api/v1/health/ready response check. PostgreSQL, backend, frontend same setup-aa verify|
|401 / 422 / 429|Invalid login / field / limit|Email and password private-aa recheck, signup 15–256 chars, repeated attempts-na wait pannu|
|Sign out uncertain|Network interrupt|Connection restore panni Sign out thirumba. Shared computer unattended-aa vidaadhe|
|Search empty|Network, wrong ISBN, metadata incomplete|Title or author. ISBN separate. Manual entry available|
|Upload rejected|Permission, format, size, encryption|Authorized PDF, EPUB, JPEG, PNG. Max 5 MiB, 32 PDF pages / EPUB spine items, 12 MP photo. Encrypted or damaged PDF support illa|
|Queued state maarala|Worker run aagala|Same environment-la ingestion worker running-aa check. Refresh status. Cancel job queued/running-ku mattum|
|Processing failed|Extraction failure|Failed/cancelled and attempt < 3-na Retry locally. Repeated failure-na file integrity check|
|Wrong title or count|Edition mismatch|Verify extraction, correct edition-na mattum Confirm this edition. Delete file original and extracted evidence remove pannum|
|No reliable sample|Weak OCR|Review-la full transcription verify. Correction text max 1500. Paid OCR permission kudukkaadhe. OCR text tutor support guaranteed illa|
|Reader file kaanala|Photo, failed state, stale edition|PDF/EPUB and state check. File reopen. Source stamp change aana old reference historical mattum|
|Saved place and percent differ|Jump vs reading claim|Confirm padicha pages mattum. Wrong claim withdraw panni correct pannu|
|Network lost during save|Pending event|Same tab-la Retry saved event. Pending discard server write cancel illa. Full offline sync guarantee illa|
|No plan|No capacity, EPUB pace missing|Explicit sections/hour, start date, units, deadline check. Suggest daily minutes selected-na fixed daily input maarum|
|Insufficient evidence|Unsupported question, unread passage, wrong book|Correct file read and confirm, saved position check. Valid note source choose. Example page 1 “Where does water flow?”|
|Voice disabled|No consent, provider disabled, mic blocked|Type question. Transcript human verify. Mixed translation button disabled. Paid authorization bypass pannaadhe|
|Quiz illa|Interval, no reliable text, used question|Every 1, format change, continue reading. English term regex nala Tamil-only quiz gap irukku|
|No recall estimate|Rating evidence illa|Plan review → Reveal → rating. Free minutes and due date check|
|Graph blank|No eligible evidence, filter|Find concept clear, All books, All types, Refresh graph. Graph links limited rules|
|Recovery kaanala|Active gap < 7, no claims, paused, completed|Latest date and Journey state check. Demo history-a real progress maadhiri create pannaadhe|
|No final review|Remaining units or no suitable practice content|All real units confirm pannu. Supported text check. Assessment optional|
|Dashboard missing book|Current library page mattum|My books → More books / Previous books → Refresh dashboard. Export current page mattum|

## Evidence limits

- [Local testing](../STAGE_20_VALIDATION.md) Stage 20-la 239/240 backend tests executed and passed, one rollback excluded. 17 Edge checks + separate demo. Indha training-la fresh write tests repeat pannala.
- [Measurement](../FINAL_AI_EVALUATION.md) 45/50 original retrieval hits, 20/20 negative abstentions, 8 explicit relations, 40 generated choice restorations. Five misses, Tamil quiz zero. Long-term retention or expert grading validate pannala.
- [Speech](../FINAL_SARVAM_VERIFICATION.md) 3 synthetic STT samples pooled word edits 5/11, character edits 25/69. Tamil transcription meaning kooda maaralaam. Historical live response production guarantee illa.
- [Security](../FINAL_SECURITY_REPORT.md) Pillow 13.0.0 advisory historical review-la open. Direct ImageMath use kandupidikkala. Idhu fresh vulnerability audit illa. Full account erasure and automatic audit expiry complete illa.
- [Known limits](../FINAL_LIMITATIONS.md) Stage 8 reconstructed baseline original raw bytes proof illa. Shared account drop 0.31 credits full attribution illa. Last verified historical balance 1,099.69 credits current live balance-nu assume pannaadhe. Live OCR, large-scale load, continuous availability, classroom learning outcomes unverified.
- Windows setup, pinned model download, installed browser and voices depend aagum. Standalone mobile app, unsupported settings page, automatic book licensing, general-purpose free chat maadhiri features assume pannaadhe.

## Already installed local project start panna

Existing services already running-na duplicate start pannaadhe. Keela normal development instructions. Separate clean demo setup-ku [demo guide](../DEMO_GUIDE.md). Personal data change aaga koodaadhu-na screenshots-only practice choose pannu. Indha commands guide-la example mattum.

PowerShell terminal 1 — local database and API

```powershell
Set-Location C:\sarvam
powershell.exe -NoProfile -File tests/postgres.ps1 start
$env:APP_ENV="development"
$env:AKSHAR_SPENDING="disabled"
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --no-access-log --no-proxy-headers
```

Terminal 2 — document worker

```powershell
Set-Location C:\sarvam
$env:APP_ENV="development"
$env:AKSHAR_SPENDING="disabled"
.\.venv\Scripts\python.exe -m backend.ingestion.worker
```

Terminal 3 — already built frontend

```powershell
Set-Location C:\sarvam\frontend
.\node_modules\.bin\next.cmd start -H 127.0.0.1 -p 3000
```

AKSHAR_SPENDING OCR path-ku mattum. Other provider settings separate. Default local setup-la live configurations enable pannaadhe. Work mudinja nee start panna services-ku mattum Ctrl+C. Database nee start panni vera use illa-na root-la powershell.exe -NoProfile -File tests/postgres.ps1 stop.
