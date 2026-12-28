# Reproducibility record

Clean Windows directory on the same host, separate Git initialization, virtual environment, node_modules, model and PostgreSQL data directory. No private environment file copied. This verifies application installation on the available platform. Host tools and download caches were shared.

1. Extracted the 349-member candidate archive with SHA-256 27ecd02af92fdff75452ae9a6717dd2a107c99dca13d02232cc654b57e1aeddc. Final documentation was added afterward. The final archive check compares each non-documentation root file plus all four specifications, backend, frontend, test and demo fixture byte against the extracted installation. The candidate README was the Stage 19 version archived as PRE_STAGE20_SETUP.md. The final README documents the setup after testing. The final container itself was not installed a second time.
2. Follow README.md. Python 3.13.3 installed from a fresh wheel directory using the pinned requirements and pip install --no-index --find-links against that directory. 69 pins, pip check clean. Node 24.15 and npm 11.12.1 installed 185 packages with npm ci --prefer-offline --no-audit. npm ls, ESLint, TypeScript and production build passed.
3. An initial shell ran a build and started PostgreSQL in the original directory. Stopped that instance before provisioning and repeated setup in the isolated path. Verified the cluster directory before use. Only disposable targets used for the clean tests.
4. Provisioned dev, test and migration_test locally. Forward upgrades reached 0012_gateway on all three with no Alembic drift. Downloaded and verified pinned MiniLM files and restored sanitized inputs using python -m tests.prepare_demo.
5. Run the README regression commands before starting the worker. For evaluation run python -m tests.evaluate_final, python -m tests.evaluate_stage19 and python -m tests.load_final in test mode. Never point the tests at personal records.
6. Follow DEMO_GUIDE.md to start the test API, worker and production-built frontend on loopback. Use APP_ENV=test and AKSHAR_SPENDING=disabled. From frontend repeat the scripts with the following PowerShell commands. The recorded run grouped some independent pairs. The scripts require Edge. The demo replaces screenshots in the working copy.

```powershell
foreach ($name in 'dashboard','auth','workflow','library','practice','planner','recovery','insight','graph','memory','learning','quiz','voice','study','reading','tutor','document') {
    node "$name-check.mjs"
    if ($LASTEXITCODE) { throw $name }
}
node demo.mjs
```

The application opened via Edge. All 17 checks and integrated capture passed. Open Library responses and historical speech were simulated. No live key needed. No database downgrade performed. Stop services before stopping the disposable database. Use the external checksum before extraction and SHA256SUMS.txt before regenerating captures.
