# Stage 1 validation · 2026-12-26

**PASS** for the environment only. Stage 2 remains locked pending explicit owner approval. No account, app schema, provider integration or product workflow implemented.

| ID | Criterion | Evidence | Result |
|---|---|---|---|
| S1-01 | Repository inventory completed | Initial inventory C0 | PASS |
| S1-02 | Existing unrelated files preserved | Five matching hashes C29 | PASS |
| S1-03 | All four Stage 0 specification files present | Four root documents C29 | PASS |
| S1-04 | Stage 0 specification hashes unchanged | SHA-256 C29 | PASS |
| S1-05 | Locked 21-stage roadmap preserved | 21 ordered stages C29 and prompt comparison | PASS |
| S1-06 | All 20 functional modules preserved | 20 registry entries C29 | PASS |
| S1-07 | Requirement baseline remains consistent | 78 + 40, C01–C03 C29 | PASS |
| S1-08 | Runtime and machine capabilities documented | C1–2 and setup | PASS |
| S1-09 | Python environment established and verified | C5 and C27 distinct interpreter | PASS |
| S1-10 | Backend dependency setup reproducible | C6, C27 pip pins | PASS |
| S1-11 | Minimal FastAPI application runs | Uvicorn startup and C21 | PASS |
| S1-12 | Backend health check succeeds | C21 HTTP 200 | PASS |
| S1-13 | Frontend dependency setup reproducible | C18 clean npm ci | PASS |
| S1-14 | Next.js development foundation runs | Next dev and C24 HTML | PASS |
| S1-15 | Frontend build succeeds | C23 static generation | PASS |
| S1-16 | PostgreSQL development connectivity verified | C14 private psql returned 1 | PASS |
| S1-17 | Safe environment-variable template provided | Blank secret fields in .env.example | PASS |
| S1-18 | Private credentials excluded from Git and client code | C26 ignore and static scan | PASS |
| S1-19 | Sarvam provider documentation reviewed | Linked provider review | PASS |
| S1-20 | Provider verification limitations explicitly recorded | No account verification claimed | PASS |
| S1-21 | Baseline automated tests executed | Final pytest run below | PASS |
| S1-22 | Applicable code-quality checks executed | Ruff and C23 | PASS |
| S1-23 | No unauthorized paid API usage | Documentation only, zero requests | PASS |
| S1-24 | Development instructions are reproducible | Setup guide and executed installs | PASS |
| S1-25 | No premature Stage 2 implementation | Source inventory, health only | PASS |
| S1-26 | Stage 2 approval gate preserved | Owner gate, no Stage 2 work | PASS |

## Execution notes

Executed in PowerShell at C:\sarvam. Commands below are historical evidence, including initial installation trials. Use [setup](ENVIRONMENT_SETUP.md) for clean reproduction. Exit values refer to the shell batch, with individual codes where captured. Background launch sessions were explicitly stopped. See [audit](REPO_AUDIT.md) for identical initial and final SHA-256 values, [dependencies](DEPENDENCY_REGISTER.md) for final versions, [provider review](PROVIDER_CAPABILITY_REPORT.md) for sources. Initial UTF-8 readback matched the approved closure in all four documents, including every named delivery item. Owner authorization changes only the Stage 1 gate.

### Initial frontend installation · exit 0

After creating frontend, backend, tests and docs and the private package manifest, ran in frontend:

```powershell
npm.cmd install --save-exact next@16.5.3 react@19 react-dom@19 --no-fund
npm.cmd install -D -E typescript@5 @types/node@24 @types/react@19 @types/react-dom@19 tailwindcss@4 @tailwindcss/postcss@4 eslint@9 eslint-config-next@16.5.3 --no-fund
```

25 then 341 packages added. ESLint 9.39.5 deprecated. See C13 and C18 for resolution.

### Final backend tests · exit 0

```powershell
.\.venv\Scripts\python.exe -m pytest -q; "pytest=$LASTEXITCODE"; .\.venv\Scripts\ruff.exe check backend tests; "ruff=$LASTEXITCODE"; .\.venv\Scripts\ruff.exe format --check backend tests; "format=$LASTEXITCODE"; git check-ignore .local/pg-password backend/.env frontend/.env.local; git remote; git ls-files --others --exclude-standard
```

Pytest 3 passed in 1.55s, no warnings (0). Ruff lint clean (0), format 2 already formatted (0). Git remote empty. Private paths ignored.

### Server sessions

An initial combined launch and force-stop wrapper was blocked before execution (no exit code). Used interactive servers with normal Ctrl+C shutdown instead.

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# Separate frontend terminal
Set-Location frontend; $env:NEXT_TELEMETRY_DISABLED='1'; npm.cmd run dev
```

Uvicorn reported application startup complete and GET /health 200 on 127.0.0.1:8000. Next ready in 1366 ms with GET / 200 on 127.0.0.1:3000. C21 and C24 are separate HTTP probes. Both terminal sessions returned 1 on deliberate Ctrl+C (batch termination confirmed for npm). Uvicorn confirmed shutdown. Listener inspection found no remaining 3000, 8000 or 55432 listeners.

Skipped visual browser, Vitest, Playwright and optional web-to-API request. SSR verification and independent HTTP checks cover this minimal foundation. Docker, vector service, GPU inference, OCR and database schemas deferred. Live Sarvam checks pending explicit spending approval. No keys or account balance verified. Approved and used 0 credits, 0 model requests, 0 input/output units, 0 failures/retries. Reported group headroom 20 of 20, proposed 650 cap and 450 reserve unchanged.

## Command record

### C0 · exit 1

Root and 5 hashes in audit. Git status and remote failed as expected before initialization.

```powershell
Get-Location; Get-ChildItem -Force | Select-Object Name,Length; Get-FileHash *.md,*.zip | ForEach-Object { "$($_.Hash) $($_.Path)" }; git status -sb; git remote
```

### C1 · exit 0

Windows, capacity, runtime and command inventory in setup. No DATABASE_URL or SARVAM_API_KEY present. Absent tools suppressed by discovery.

```powershell
Get-CimInstance Win32_OperatingSystem | Format-List Caption,OSArchitecture,Version,TotalVisibleMemorySize; Get-CimInstance Win32_Processor | Format-List Name,NumberOfLogicalProcessors; Get-CimInstance Win32_VideoController | Format-List Name,DriverVersion; (Get-PSDrive C).Free; Get-Command python,py,node,npm.cmd,git,docker,psql,postgres,ffmpeg,nvidia-smi,qdrant,uv -ErrorAction SilentlyContinue | Format-Table Name,Source; Get-Service *postgres*,*docker*; Test-Path 'C:\Program Files\PostgreSQL'; Test-Path Env:DATABASE_URL; Test-Path Env:SARVAM_API_KEY; python --version; python -m pip --version; node -v; npm.cmd -v; git --version
```

### C2 · exit 0

18.4 server and client, 5432 accepting, NVIDIA 596.36, uv 0.12.12, npm registry Next 16.5.3 requires Node >=20.9.0. Created venv.

```powershell
$b='C:\Program Files\PostgreSQL\18\bin'; & "$b\postgres.exe" --version; & "$b\psql.exe" --version; & "$b\pg_isready.exe" -h 127.0.0.1 -p 5432; nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv; uv --version; Get-NetTCPConnection -State Listen | Where-Object LocalPort -in 3000,8000,55432; npm.cmd view next version engines --fetch-retries=0; python -m venv .venv
```

### C5 · exit 0

Distinct .venv prefix and Python313 base. Initial package scaffold present.

```powershell
.\.venv\Scripts\python.exe -c "import sys; print(sys.prefix,sys.base_prefix); assert sys.prefix != sys.base_prefix"; Get-ChildItem -Name; Get-Content frontend/package.json
```

### C6 · exit 0

Resolved 24 pinned packages including FastAPI 0.168.5. See lock.

```powershell
.\.venv\Scripts\python.exe -m pip install --disable-pip-version-check --progress-bar off -q fastapi pydantic uvicorn httpx pytest ruff; if ($LASTEXITCODE -eq 0) { .\.venv\Scripts\python.exe -m pip freeze | Set-Content -Encoding ascii backend/requirements.txt; Get-Content backend/requirements.txt }
```

### C8 · exit 0

Initialized main, no commits. Private paths ignored, template visible.

```powershell
Get-Content frontend/package.json; Get-Process node,python -ErrorAction SilentlyContinue | Select-Object Id,CPU; Get-ChildItem frontend -Name; git init -b main; git check-ignore .env .local/data .venv/Scripts/python.exe frontend/.env.local frontend/node_modules/next; git status -sb
```

### C9 · exit 0

No broken requirements. 3 passed with deprecated TestClient adapter warning. Ruff clean, 2 formatted. Replaced adapter with HTTPX ASGITransport without changing assertions.

```powershell
.\.venv\Scripts\python.exe -m pip install -q --disable-pip-version-check -r backend/requirements.txt; .\.venv\Scripts\python.exe -m pip check; .\.venv\Scripts\python.exe -m pytest -q; .\.venv\Scripts\ruff.exe check backend tests; .\.venv\Scripts\ruff.exe format --check backend tests; Get-Content frontend/package.json
```

### C12 · exit 0

Inspected package versions and confirmed warning origin in Starlette.

```powershell
Get-Content frontend/package.json; Get-Content .venv/Lib/site-packages/starlette/testclient.py -First 42
```

### C13 · exit 0

ESLint 9 unsupported. ESLint 10 trial produced peer warnings despite lint=0, types=0, build=0. Next added allowJs. npm reported zero vulnerabilities.

```powershell
Set-Location frontend; $env:NEXT_TELEMETRY_DISABLED='1'; npm.cmd install -D -E eslint@10 --no-fund; if ($LASTEXITCODE) {exit $LASTEXITCODE}; npm.cmd run lint; "lint=$LASTEXITCODE"; npm.cmd run typecheck; "types=$LASTEXITCODE"; npm.cmd run build
```

### C14 · exit 0

ACL applied, private cluster started on loopback 55432, SELECT 1 returned 1, cluster stopped. No application schema.

```powershell
powershell.exe -NoProfile -File tests/postgres.ps1 check
```

### C17 · exit 0

Diagnostic detected invalid ESLint peer ranges for import, jsx-a11y and react plugins. Pipeline exit reflects final manifest read, not peer validity.

```powershell
Set-Location frontend; npm.cmd ls eslint 2>&1 | Select-String 'invalid' | Select-Object -First 3; Get-Content package.json
```

### C18 · exit 0

Removed conflicting preset. npm ci installed 164 packages and reported 0 vulnerabilities. npm ls listed @emnapi/runtime, @img/sharp-wasm32 and tslib as extraneous after clean install. No direct dependency on these optional artifacts. Final ESLint peer check below.

```powershell
Set-Location frontend; npm.cmd pkg delete devDependencies.eslint-config-next; npm.cmd install -D -E @next/eslint-plugin-next@16.5.3 typescript-eslint@8 @eslint/js@10 --no-fund; if ($LASTEXITCODE) {exit $LASTEXITCODE}; npm.cmd ci --no-fund; if ($LASTEXITCODE) {exit $LASTEXITCODE}; npm.cmd ls --depth=0
```

### C21 · exit 0

HTTP 200 {"status":"ok"}.

```powershell
$r=Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/health; $r.StatusCode; $r.Content; if ($r.Content -ne '{"status":"ok"}') {throw 'health'}
```

### C23 · exit 0

ESLint dependency tree, typecheck, lint and production build each exited 0. Next 16.5.3 compiled and generated 3/3 static pages.

```powershell
Set-Location frontend; $env:NEXT_TELEMETRY_DISABLED='1'; npm.cmd ls eslint > $null; "peer=$LASTEXITCODE"; npm.cmd run typecheck; "typecheck=$LASTEXITCODE"; npm.cmd run lint; "lint=$LASTEXITCODE"; npm.cmd run build
```

### C24 · exit 0

HTTP 200, expected SSR heading and development text, no key name. Inspected generated Next AGENTS.md.

```powershell
$r=Invoke-WebRequest -UseBasicParsing http://127.0.0.1:3000/; $r.StatusCode; if ($r.Content -notmatch '<h1[^>]*>BIBLION</h1>' -or $r.Content -notmatch 'Frontend development foundation' -or $r.Content -match 'SARVAM_API_KEY') { throw 'Unexpected HTML' }; 'SSR content OK'; Get-Content frontend/AGENTS.md -First 20; git status --short -uall
```

### C25 · exit 1

No remaining test listeners. Initial scan failed because multiple false booleans from Select-String -Quiet form a truthy array. Follow-up counted actual matching files.

```powershell
Get-Content frontend/package.json; Get-NetTCPConnection -State Listen | Where-Object LocalPort -in 3000,8000,55432; Get-Command docker-compose,pg_config -ErrorAction SilentlyContinue; Test-Path 'C:\Program Files\Docker\Docker\Docker Desktop.exe'; if (Get-ChildItem frontend/app,frontend/.next/static -Recurse -File -Include *.js,*.tsx | Select-String -Quiet -Pattern 'SARVAM_API_KEY|NEXT_PUBLIC_SARVAM') {throw 'client key reference'}; 'No client key references'; git check-ignore .env .local/pg-password frontend/.env.local .venv backend/.env; git ls-files --others --exclude-standard .env.example
```

### C26 · exit 0

30 source and built files, 0 matching files. Private paths ignored, example visible. Ancillary local guide lookup used a missing path, corrected below. Hashes matched.

```powershell
$files=Get-ChildItem frontend/app,frontend/.next/static,frontend/.next/dev/static -Recurse -File -Include *.js,*.tsx; $files.Count; $hits=@($files | Select-String -List -Pattern 'SARVAM_API_KEY|NEXT_PUBLIC_SARVAM'); $hits.Count; $hits | Select-Object Path; if ($hits.Count) {throw 'client key reference'}; git check-ignore .env .local/pg-password frontend/.env.local .venv backend/.env; git ls-files --others --exclude-standard .env.example; Get-Content frontend/node_modules/next/dist/docs/01-app/01-getting-started/01-installation.md -First 14; Get-FileHash *.md,*.zip | ForEach-Object { "$($_.Hash) $($_.Path)" }
```

### C27 · exit 0

Found installed guide path. autocrlf true. pip check clean, pinned installation succeeded, .venv executable confirmed.

```powershell
Get-ChildItem frontend/node_modules/next/dist/docs -Recurse -Filter '*installation*' | Select-Object -First 3 FullName; git config --get core.autocrlf; Get-Content frontend/package.json | ConvertFrom-Json | Select-Object name; .\.venv\Scripts\python.exe -m pip check; .\.venv\Scripts\python.exe -m pip install -q --disable-pip-version-check -r backend/requirements.txt; if ($LASTEXITCODE) {exit $LASTEXITCODE}; .\.venv\Scripts\python.exe -c "import sys; assert sys.prefix != sys.base_prefix; print(sys.executable)"
```

### C28 · exit 0

Read local installation guide, confirmed package name, Git status and hashes.

```powershell
Get-Content frontend/node_modules/next/dist/docs/app/getting-started/installation.md -First 10; Get-Content frontend/package.json | ConvertFrom-Json | ForEach-Object {$_.name}; git status -sb; Get-FileHash *.md,*.zip | ForEach-Object { "$($_.Hash) $($_.Path)" }
```

### C29 · exit 0

All five digests matched audit. All assertions passed.

```powershell
@'
from pathlib import Path
import hashlib,re
files = [Path(n) for n in ['PROJECT_SCOPE.md','REQUIREMENTS.md','MODULE_REGISTRY.md','ACCEPTANCE_CRITERIA.md']]
p,r,m,a=[f.read_text(encoding='utf8') for f in files]
audit=Path('docs/REPO_AUDIT.md').read_text(encoding='utf8')
for f in files+[Path('ACCEPTANCE_CRITERIA.zip')]:
    digest=hashlib.sha256(f.read_bytes()).hexdigest().upper()
    assert digest in audit
    print(f,digest)
st=re.findall(r'^\| (\d+) \| ([^|]+) \|',p,re.M)
assert [int(i) for i,_ in st]==list(range(21))
assert all(f'| {i} | {name} |' in a for i,name in st)
assert len(re.findall('^## M[0-9]{2} ',m,re.M))==20
fr=re.findall(r'^\| (FR-M\d+-\d+) ',r,re.M)
nf=re.findall(r'NFR-\d+',r)
assert len(fr)==len(set(fr))==78 and len(nf)==len(set(nf))==40
assert [sum(x.startswith(k) for x in fr) for k in ('FR-M04','FR-M09')]==[5,5]
assert '| FR-M04-003 | MUST | 3,4 |' in r
for lo,hi,n in [('Edge cases','Evaluation protocol',36),('Evaluation protocol','Security and credit verification',22)]:
    assert len(re.findall(r'^\| \d+ \|',a.split('## '+lo)[1].split('## '+hi)[0],re.M))==n
assert a.count('- [ ] ')==13
print('21 stages, 20 modules, 78+40, 36 cases, 22 categories, 13 deliveries OK')
'@ | .\.venv\Scripts\python.exe -
```
