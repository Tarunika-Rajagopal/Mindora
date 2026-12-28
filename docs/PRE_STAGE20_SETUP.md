# BIBLION | Stage 19 | Complete Testing, Security and Robustness

Stage 20 remains locked. The four root specifications are immutable. See [architecture](SYSTEM_ARCHITECTURE.md), [schema](DATABASE_SCHEMA.md), [security](AUTHENTICATION_SECURITY.md), [API](API_CONTRACTS.md), [dependencies](DEPENDENCY_REGISTER.md) and [Stage 2 history](STAGE_02_VALIDATION.md).

## Stages 15–19

[Stage 15 validation](STAGE_15_VALIDATION.md) · [Stage 16 validation](STAGE_16_VALIDATION.md) · [Stage 17 validation](STAGE_17_VALIDATION.md) · [Stage 18 validation](STAGE_18_VALIDATION.md) · [Stage 19 validation](STAGE_19_VALIDATION.md)

Open **Reading dashboard** in Library to review and export the current page. Open **Reading & progress** to resume after a seven-day gap or read an attached document. Use **Practice and teach-back** after confirming reading. The final review is optional after complete document coverage. Spoken explanations use local playback and a self-confirmed transcript. **Suggest next action** checks current evidence and available reviews. No paid spending is enabled by these features.

For verification follow [the evaluation protocol](STAGE_19_PROTOCOL.md). Use only the isolated test database and run worker-backed browser checks separately from Pytest. The authorized regression command is `python -m pytest -q --tb=short --deselect=tests/test_database.py::test_migration_cycle` because that test performs prohibited migration rollbacks. See [the completion report](STAGES_15_19_COMPLETION_REPORT.md).

## Stages 8–14

[Stage 8 validation](STAGE_08_VALIDATION.md) · [Stage 9 validation](STAGE_09_VALIDATION.md) · [Stage 10 validation](STAGE_10_VALIDATION.md) · [Stage 11 validation](STAGE_11_VALIDATION.md) · [Stage 12 validation](STAGE_12_VALIDATION.md) · [Stage 13 validation](STAGE_13_VALIDATION.md) · [Stage 14 validation](STAGE_14_VALIDATION.md)

Install the current Python requirements and run `npm ci` inside frontend. From the project root run `python -m tests.setup_minilm` once for local retrieval weights and apply the migration loop below. Keep paid calls disabled. Voice requires separate spending authorization and server configuration. See [Stage 10 validation](STAGE_10_VALIDATION.md) for replay and live evidence.

In Library, open a document, confirm pages read and use the reading checkpoint to answer questions and inspect learning evidence. Expand **Personal knowledge graph** in each book to compare concepts. Select a term, follow a cited connection or filter by book. Refresh after changing notes or progress. Reading history and review ratings are personal. Quiz scores and memory estimates are limited signals.

See [Stage 7 validation](STAGE_07_VALIDATION.md). In Library open **Reading & progress** on a saved edition. Read attached PDF or EPUB files or log printed pages without a file. Confirm reading separately from navigation. Review claims before previewing and confirming an updated plan. Run `python -m tests.evaluate_reading` before `node reading-check.mjs` in frontend with the browser test setup below.

Run the migration loop below to reach 0012_gateway. In Library choose **Start with a title or concept** for a temporary suggestion or **Why read this book?** for saved guidance. Choose a goal and genre, then generate. Reopen to check for changed sources. English output only. No additional dependencies or provider credentials required. Leave spending disabled. Run `python -m tests.evaluate_insights` from the root and `node insight-check.mjs` from frontend with the Stage 4 browser setup below.

In **Library → Reading planner**, choose a saved book, verify its extent and enter your remaining minutes. Set a deadline or duration per book. Preview the full calendar before confirming. Reopen to revise all current commitments together. Confirm actual positions manually after missed dates. History shows intentions only. A preview expires after ten minutes or an API restart.

Run `python -m tests.evaluate_planner` and `python -m pytest -q tests/test_planner.py` from the repository root. With the existing browser test setup below, run `node planner-check.mjs` from frontend. No new service, environment variable or paid API is required.

## Windows PowerShell

Use Python 3.13.3, PostgreSQL 18.4 tools, Node 24.15.0 and npm 11.12.1. Run from C:\sarvam. In each Python terminal prepend the virtual environment below. On a fresh checkout run the install steps. Never replace an existing .local directory. A new cluster generates role credentials under the restricted .local folder. Never commit or distribute it. No cloud credentials required.

```powershell
Set-Location C:\sarvam
if (!(Test-Path .venv)) { python -m venv .venv }
$env:Path="$PWD\.venv\Scripts;$env:Path"
python -m pip install -r backend/requirements.txt
npm.cmd ci --prefix frontend
powershell.exe -NoProfile -File tests/postgres.ps1 start
python -m backend.localdb
foreach ($t in 'dev','test','migration_test') {
  alembic -c backend/alembic.ini -x target=$t upgrade head
  if ($LASTEXITCODE) { throw 'Migration failed' }
}
```

For repeat sessions start only the stopped private cluster and the two servers. Use process environment variables per .env.example. Files are not auto-loaded. Keep DATABASE_URL unset locally. Never run the Stage 1 cluster check while it is running. If an existing cluster is running, skip start.

```powershell
# Terminal A, with venv on PATH
$env:APP_ENV='development'
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --no-access-log --no-proxy-headers
# Terminal B, from the root
Set-Location frontend
$env:NEXT_TELEMETRY_DISABLED='1'
npm.cmd run dev
```

Use http://127.0.0.1:3000/register and /login on this exact host. Check http://127.0.0.1:8000/health and /api/v1/health/ready. No other browser origin is trusted. Stop servers with Ctrl+C.

## Verification

Stop Next development before building. Keep the private cluster running. The migration test recreates identity tables only in biblion_migration_test. Integration fixtures use random accounts in biblion_test and leave those rows isolated. Never use personal data there.

```powershell
python -m pytest -q --tb=short --deselect=tests/test_database.py::test_migration_cycle
ruff check backend tests
ruff format --check backend tests
python -m pip check
Set-Location frontend
npm.cmd run lint
npm.cmd run typecheck
npm.cmd ls --all
npm.cmd run build
Set-Location ..
python tests/check_private.py
```

For the Edge browser check, restart Terminal A with APP_ENV set to test instead of development. In frontend run the next command, then execute the browser check from a third terminal at the root. It refuses a server without the test readiness header.

```powershell
.\node_modules\.bin\next.cmd start -H 127.0.0.1 -p 3000
# Third terminal at root
node frontend/auth-check.mjs
```

Stop both servers, then run `powershell.exe -NoProfile -File tests/postgres.ps1 stop` at the root. Restore development mode in the backend terminal. No application should use port 5432.

## Stage 3 library

Run the migration loop above even on a Stage 2 installation. Open /account and choose **Open my library**. Search by title and author together or separately, or use an ISBN alone. Review the edition, source and any conflicts before saving. Manual entry requires a title and works with the local application and database even when external sources are unavailable. Saving metadata grants no access to book text.

See the [Stage 3 report and matrix](STAGE_03_VALIDATION.md) and [metadata operations guide](BOOK_METADATA_ACQUISITION.md). The Stage 2 validation is historical. Historical migration-cycle testing used only a disposable database. Exclude that test under the current no-rollback instruction.

Stage 3 references include [architecture and sequence](BOOK_METADATA_ARCHITECTURE.md), [provider audit](METADATA_PROVIDER_REPORT.md) and [metadata ownership](METADATA_SCHEMA_AND_PROVENANCE.md). The Google Books placeholder does not activate the adapter. Use the [certification matrix](STAGE_03_VALIDATION.md) for gate evidence. Stages 4 through 20 require separate approval.

## Stage 4 | Attach and verify authorized documents

Run the migration loop above even on an existing Stage 3 installation. Use the same Python environment and APP_ENV for FastAPI and this additional worker terminal. Start from the repository root.

```powershell
$env:Path="$PWD\.venv\Scripts;$env:Path"
$env:APP_ENV='development'
$env:AKSHAR_SPENDING='disabled'
python -m backend.ingestion.worker
```

Open a saved book in the library and choose **Attach or verify files**. Confirm local permission and attach a PDF, EPUB, JPEG or PNG. Limits are 5 MiB, 32 PDF pages or EPUB spine items and 12 megapixels per photograph. Review warnings and correct source transcriptions where needed. Original downloads and deletion are owner-only. No external processing is required. Stop the worker with Ctrl+C before stopping PostgreSQL.

For tests, stop all workers before pytest. Run `python -m tests.evaluate_documents` to create private browser fixtures. Start `python -m tests.browser_catalog` and a separate worker with APP_ENV=test and AKSHAR_SPENDING=disabled. Start the built frontend as above. Wait for the test readiness header before running `node auth-check.mjs`, `node library-check.mjs` and `node document-check.mjs` from frontend. The migration_test target is disposable and must be at head before tests.

See [certification](STAGE_04_VALIDATION.md), [architecture](DOCUMENT_INGESTION_ARCHITECTURE.md), [evidence and storage](DOCUMENT_SCHEMA_AND_PROVENANCE.md), [evaluation](DOCUMENT_EXTRACTION_EVALUATION.md), [security](DOCUMENT_INGESTION_SECURITY.md), [Akshar](SARVAM_AKSHAR_INTEGRATION.md) and [budget](STAGE_04_API_BUDGET.md).
