# BIBLION · A reading companion

A page number is easy to save. The question you had about it is easy to lose. BIBLION helps students, independent learners and returning readers tie that question to a passage, revisit missed concepts and explain how they would apply an idea. A reader controls what counts as completed reading.

[Start the demonstration](docs/DEMO_GUIDE.md) · [Watch the narrated walkthrough](demo/BIBLION.mp4) · [Presentation](demo/BIBLION.pdf) · [Final report](docs/FINAL_CERTIFICATION.md)

## What runs locally

- Choose a book by search or manual entry. Confirm its edition and record a goal. Create shared reading plans across books.
- Upload authorized PDF, EPUB or page photos. Use the digital reader or log printed pages. Save notes, highlights and questions.
- Ask about confirmed content, take optional checkpoints, inspect possible gaps, explore cited relationships and schedule recall practice.
- Resume after inactivity, explain a practical choice and export a dashboard summary. Reading completion remains independent of assessment.
- Python verifies proposed actions, reading boundaries and retries. Local retrieval combines MiniLM and term matching. NetworkX handles graph traversal and FSRS estimates recall. Optional Sarvam integrations remain disabled without separate configuration and permission.

The [module guide](docs/FINAL_MODULES.md) covers all 20 modules. [Architecture](docs/FINAL_ARCHITECTURE.md) maps Next.js, React, FastAPI, the extraction worker and PostgreSQL. See [API examples](docs/FINAL_API.md), [database tables](docs/FINAL_SCHEMA.md), [security](docs/FINAL_SECURITY_REPORT.md) and [limits](docs/FINAL_LIMITATIONS.md).

## Install on Windows

Use a new directory with a short path. Install Git, Python 3.13.3, PostgreSQL 18 tools in the default Windows location, Node 24.15.0 with npm 11 and Microsoft Edge. Use PowerShell. Ports 3000, 8000 and 55432 must be free. Never point an extracted demo at an existing database. Do not create .local before provisioning. Dependency and model downloads require internet access on first setup. No Sarvam key is needed.

```powershell
Set-Location C:\Biblion
python -m venv .venv
$env:Path="$PWD\.venv\Scripts;$env:Path"
python -m pip install -r backend/requirements.txt
npm.cmd ci --prefix frontend
powershell.exe -NoProfile -File tests/postgres.ps1 start
python -m backend.localdb
foreach ($t in 'dev','test','migration_test') {
  alembic -c backend/alembic.ini -x target=$t upgrade head
  if ($LASTEXITCODE) { throw 'Migration failed' }
}
python -m tests.setup_minilm
python -m tests.prepare_demo
npm.cmd run build --prefix frontend
```

Use the path where you extracted the ZIP instead of C:\Biblion. The model installer pins the revision and checks SHA-256. Leave DATABASE_URL unset. Configuration comes from process variables, not automatic reading of .env. Never put keys in the browser or screenshots. Review .env.example and [provider integration](docs/FINAL_SARVAM_VERIFICATION.md). Keep external disclosure and spending disabled. The packaged test server uses fixture metadata and recorded speech only.

## Run the application

From the extracted root open three terminals. In each Python terminal prepend the venv as above. Use APP_ENV=development for both normal Python processes. For the isolated walkthrough follow the demo guide instead.

```powershell
# Terminal 1
$env:APP_ENV='development'
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --no-access-log --no-proxy-headers
# Terminal 2
$env:APP_ENV='development'
python -m backend.ingestion.worker
# Terminal 3
Set-Location frontend
.\node_modules\.bin\next.cmd start -H 127.0.0.1 -p 3000
```

Open http://127.0.0.1:3000/register. Check http://127.0.0.1:8000/api/v1/health/ready. Only this frontend origin is trusted. The development catalog can contact Open Library. Use approved files only. Ingestion caps are 5 MiB, 32 PDF pages or EPUB spine items and 12 megapixels per photo. Stop app processes with Ctrl+C before stopping the private cluster with `powershell.exe -NoProfile -File tests/postgres.ps1 stop`. Restart only the cluster and app processes on later visits.

## Verify

Stop the worker and servers before pytest. Keep the local cluster running. Do not run migration rollbacks. Tests use isolated synthetic accounts in biblion_test. Run from the root with the venv active.

```powershell
python -m pip check
ruff check backend tests
ruff format --check backend tests
python -m pytest -q --tb=short --deselect=tests/test_database.py::test_migration_cycle
python -m tests.evaluate_final
npm.cmd run lint --prefix frontend
npm.cmd run typecheck --prefix frontend
npm.cmd run build --prefix frontend
```

See [the reproducibility report](docs/REPRODUCIBILITY_REPORT.md) for browser testing and the migration exclusion. Stage reports are historical snapshots. Earlier stage locks and balances are not current instructions.

## Rights

No project-wide redistribution license was supplied. Rights remain with their respective owners. This package is for the authorized local review. Original evaluation passages, synthetic demonstration data and historical speech replay are labeled. Dependencies and model weights retain their own terms. No public submission or deployment is authorized.
