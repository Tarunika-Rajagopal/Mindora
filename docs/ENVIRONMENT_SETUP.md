# Local setup · Windows PowerShell

Observed on 2026-12-26 in C:\sarvam. Windows 11 Home Single Language x64 10.0.26300, Ryzen 5 7235HS (8 logical processors), 24,842,968 KiB visible RAM and 144,520,916,992 free bytes on C at audit. RTX 3050 Laptop 6144 MiB, driver 596.36. No GPU workloads required.

Python 3.13.3 with pip 25.0.1, Node 24.15.0, npm 11.12.1, Git 2.53.0.windows.3. uv 0.12.12 detected but unused. PostgreSQL 18.4 tools are outside PATH. Docker, Compose, FFmpeg and Qdrant were not detected on PATH. Docker Desktop was absent from its standard location. No container or voice dependency is needed for these checks.

## First setup

Use standard PowerShell from the root. Select .venv\\Scripts\\python.exe in the editor or invoke it directly. No policy change or activation required. Run venv creation only on a fresh checkout.

```powershell
Set-Location C:\sarvam
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend/requirements.txt
.\.venv\Scripts\python.exe -m pip check
Set-Location frontend
npm.cmd ci
Set-Location ..
```

Only APP_NAME is read now, from the backend process environment. The default is BIBLION. To override in the API shell use $env:APP_NAME='BIBLION'. The root .env.example is a reference, not automatically loaded. If needed later, create an ignored root .env privately without overwriting an existing file. Populate future DATABASE_URL, SARVAM_API_KEY, GOOGLE_BOOKS_API_KEY and VECTOR_STORE_URL only when authorized. Keep keys out of chat, frontend shells, NEXT_PUBLIC, logs and source. Provider IDs and APP_ENV are reserved. Never use the development cluster admin as an application role.

## Start and stop

Run the following commands in separate terminals starting at the root. Stop with Ctrl+C in each terminal and confirm batch termination if prompted. Leave the existing Windows database service alone.

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

```powershell
Set-Location frontend
$env:NEXT_TELEMETRY_DISABLED='1'
npm.cmd run dev
```

Check http://127.0.0.1:3000/ for the BIBLION heading and http://127.0.0.1:8000/health for {"status":"ok"}. These processes are independent. If ports are occupied, identify the listener and avoid terminating unrelated processes.

## Private PostgreSQL check

PostgreSQL 18 binaries must be in C:\Program Files\PostgreSQL\18\bin or provide -Bin with the directory. Run as the same Windows user. The script initializes a separate cluster only when absent, restricts .local to the current SID, generates a private password and uses SCRAM. Keep .local private and out of shared archives. The check binds 127.0.0.1:55432, queries SELECT 1 in the isolated postgres database and stops it. Use start and stop separately only for an interactive session. Stop this cluster before running check again.

```powershell
powershell.exe -NoProfile -File tests/postgres.ps1 check
# Optional manual lifecycle
powershell.exe -NoProfile -File tests/postgres.ps1 start
powershell.exe -NoProfile -File tests/postgres.ps1 stop
```

If initialization was interrupted, inspect .local/postgres.log privately. Do not overwrite an existing directory or use port 5432 as a fallback. [PostgreSQL initialization reference](https://www.postgresql.org/docs/18/app-initdb.html).

## Baseline checks

Stop the web development process before building. Run from the root.

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\ruff.exe check backend tests
.\.venv\Scripts\ruff.exe format --check backend tests
Set-Location frontend
npm.cmd run typecheck
npm.cmd run lint
npm.cmd run build
Set-Location ..
```

For troubleshooting and actual outcomes see [validation](STAGE_01_VALIDATION.md). No mandatory setup blocker remains.
