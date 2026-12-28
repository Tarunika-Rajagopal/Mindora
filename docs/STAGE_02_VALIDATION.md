# Stage 2 verification · 2026-12-26

**PASS** for local identity and persistence. Stage 3 remains locked. The official Stage 2 requirement is demonstrated by real PostgreSQL users, session-derived identity, rejection of wrong-owner requests and reversible changes in a separate database. No provider or reading features.

## Immutable baseline

Initial and final SHA-256 (identical in both readings):

- 12256F5FA06975BB4283FC20B9742B11D67C86872ED0A29615DDBF5D46486720 C:\sarvam\ACCEPTANCE_CRITERIA.md
- 6C54EFCF30A3C41DA4607C53A83431C5162F45B9D3B6FF6FDB713105DC865890 C:\sarvam\MODULE_REGISTRY.md
- BA78153D15CAF73BDBFF559B5F53DB66E82640B5B7C930288D0AB8A445D75177 C:\sarvam\PROJECT_SCOPE.md
- 24367857340F297193260DA35448C35E5D2D4D106BD86DE65729F9BE85B10AD1 C:\sarvam\REQUIREMENTS.md
- F6FBFAB581C75C1A7577A653D1E72CC1C0D73C976343732944310C77C39C6132 C:\sarvam\ACCEPTANCE_CRITERIA.zip

Readback matched the approved Stage 0 closure: 21 stages, 20 modules, 78 FRs plus 40 NFRs, 36 cases, 22 evaluation groups and 13 delivery items. M04/M09 still have five each. FR-M04-003 retains 3,4. No baseline edits. The archive is preserved. Git started on main without commits or remotes. No commit, push or deployment.

## Execution evidence

Run from the root with virtual environment Scripts first on PATH. See README for prerequisites and actual startup commands. Logs below summarize observed outputs, not coverage estimates.

- Initial Get-FileHash, git status -sb -uall and specification comparison confirmed the baseline. Stage 1 rerun: python -m pytest -q (3 passed in 0.83s), ruff check backend tests, ruff format --check backend tests, python -m pip check, powershell.exe -NoProfile -File tests/postgres.ps1 check (1, clean stop), frontend npm.cmd ls --depth=0, npm.cmd run lint, npm.cmd run typecheck and npm.cmd run build succeeded, combined exit 0. The three known optional extraneous npm artifacts were visible initially.
- Python 3.13.3 and Node 24.15.0. python -m pip install --dry-run --only-binary=:all: -c backend/requirements.txt "SQLAlchemy>=2.0,<2.1" alembic "psycopg[binary]>=3.2,<4" argon2-cffi email-validator --disable-pip-version-check --progress-bar off resolved compatible distributions. npm.cmd view playwright-core version engines returned 1.66.1, Node >=20. Exit 0.
- python -m pip install --disable-pip-version-check --only-binary=:all: -c backend/requirements.txt SQLAlchemy==2.0.59 alembic==1.20.1 "psycopg[binary]==3.3.11" argon2-cffi==25.1.0 email-validator==2.4.0 -q and python -m pip freeze to backend/requirements.txt. In frontend npm.cmd install --save-dev --save-exact playwright-core@1.66.1 --no-fund and npm.cmd ls playwright-core reported one addition and no audit vulnerabilities. Exit 0.
- powershell.exe -NoProfile -File tests/postgres.ps1 start and python -m backend.localdb exit 0. Port 5432 untouched. Direct dev runtime query returned biblion_dev, biblion_dev_app, 55432 and 1. For dev, test and migration_test run alembic -c backend/alembic.ini -x target=TARGET upgrade head then current and check. All reported 0001_identity (head) and No new upgrade operations detected. Disposable downgrade base, upgrade head and check exit 0. The automated cycle also compares table inventories. No development downgrade.
- First unchanged foundation rerun after backend changes: 3 passed. Expanded suite: 13 passed, then 18 passed with database checks. Final python -m pytest -q --tb=short: 18 passed in 21.57s, exit 0, no failures or skips. No coverage run. Ruff initially found 13 findings (exit 1). Imports sorted, exception types narrowed and transaction context combined. One documented catch-all remains at the final ASGI redaction boundary. ruff check backend tests, ruff format --check backend tests (16 formatted including scan utility), python -m pip check (No broken requirements found) passed.
- Frontend ESLint initially exited 1 on seven undefined global references in the browser utility. Imported Node console and qualified browser globals. Final npm.cmd run lint, npm.cmd run typecheck, npm.cmd ls --all and npm.cmd run build all exited 0. Next 16.5.3 generated 6/6 static pages including framework routes. 
- APP_ENV=test Uvicorn and Next on 127.0.0.1:8000 and :3000. node frontend/auth-check.mjs using Edge first exited 1 on an ambiguous alert locator. Scoped to main, then passed on dev. Requiring a strict logout body exposed a 422 on the built app (browser exit 1). Client now submits {}. Final built app exit 0: anonymous redirected, register 202, login 401 then 200, account reload and mobile width OK, logout 200, logout redirect and interrupted network feedback OK. At 390×844 the account did not overflow. With Uvicorn actually stopped, Edge also showed “We can’t reach the account service. Please try again.” The proxy logged connection refusal without a credential. Local unauthenticated screenshots in .local/login.png and .local/register.png. Server shells exited 1 after deliberate Ctrl+C.
- git check-ignore verified private paths. python tests/check_private.py checks all Git-visible files and built static and app artifacts for actual local secret values, backend-only frontend references and potential embedded database URLs. No matches. This targeted check cannot establish absence of every possible secret. Tests use generated credentials only. Production TLS, external proxies, load, visual accessibility audits and multi-process throttling remain unverified.
- No Sarvam calls, retries, tokens, audio, pages, characters or credits. Reported total 1,100, proposed cap 650, protected reserve 450 and shared 20 unchanged. Account balance unverified.

## Gates

| ID | Requirement | Evidence | Result |
|---|---|---|---|
| S2-01 | All four Stage 0 documents remain unchanged | Initial and final SHA-256 matched for four files | PASS |
| S2-02 | Locked 21-stage roadmap preserved | 21 numbered names unchanged | PASS |
| S2-03 | All 20 approved modules preserved | 20 unchanged registry entries | PASS |
| S2-04 | Stage 2 requirement traceability documented | SYSTEM_ARCHITECTURE maps NFRs and workflow | PASS |
| S2-05 | Actual system architecture documented | Mermaid diagram and service decisions | PASS |
| S2-06 | Modular backend boundaries established | Routes, identity, repository and pool separated | PASS |
| S2-07 | New dependencies pinned and documented | 38 Python pins, npm lock and register | PASS |
| S2-08 | Isolated PostgreSQL development connection operational | biblion_dev_app returned 1 on 55432 | PASS |
| S2-09 | Dedicated test database verified | test fixture asserts live database and role | PASS |
| S2-10 | Database privileges appropriately restricted | Both runtime roles checked, CREATE denied | PASS |
| S2-11 | Authorized database schema implemented | users and auth_sessions plus Alembic metadata only | PASS |
| S2-12 | Database constraints and indexes verified | Inspector checks and SQLSTATE 23505/23503 | PASS |
| S2-13 | Version-controlled Alembic migrations operational | 0001_identity head, Alembic check clean | PASS |
| S2-14 | Migration upgrade and downgrade verified safely | Disposable downgrade and upgrade in test_migration_cycle | PASS |
| S2-15 | Transaction rollback and cleanup verified | Duplicate insertion rolled back and checkedout()==0 | PASS |
| S2-16 | Functional user registration | Registration 202 including duplicate races | PASS |
| S2-17 | Functional user login | Login 200 for valid credentials, 401 otherwise | PASS |
| S2-18 | Secure password hashing verified | Argon2id salt and persisted hash assertions | PASS |
| S2-19 | Session expiration and integrity verified | Old, altered and expired token rejection | PASS |
| S2-20 | Functional logout and session revocation | Logout 200, old token rejected | PASS |
| S2-21 | Authenticated account retrieval operational | me returns exact three-field identity | PASS |
| S2-22 | Unauthorized requests rejected | Anonymous access 401 and redirect | PASS |
| S2-23 | Cross-user data isolation verified | Two owners and spoofed IDs rejected | PASS |
| S2-24 | Authentication error and throttling controls verified | Generic denial and ninth attempt 429 | PASS |
| S2-25 | CSRF, CORS and cookie controls verified | CSRF, foreign origin, HttpOnly and SameSite assertions | PASS |
| S2-26 | Versioned API structure and validated contracts | OpenAPI lists six routes, strict validation | PASS |
| S2-27 | Existing liveness and new readiness checks operational | Liveness stays 200, readiness 200 or 503 | PASS |
| S2-28 | Registration frontend connected to real backend | Edge register 202 through Next | PASS |
| S2-29 | Login frontend connected to real backend | Edge invalid and valid login | PASS |
| S2-30 | Protected frontend shell and logout operational | Identity reload, logout and access loss | PASS |
| S2-31 | Complete browser authentication workflow verified | Final browser script exit 0 | PASS |
| S2-32 | Credentials excluded from tracked and client-side files | Git ignore and private value scan | PASS |
| S2-33 | Sensitive data excluded from API responses and logs | caplog, no hash in account JSON, sanitized errors | PASS |
| S2-34 | All mandatory automated tests passing | 18 passed including original three | PASS |
| S2-35 | Backend quality checks passing | Ruff checks and pip check exit 0 | PASS |
| S2-36 | Frontend lint, type check and production build passing | ESLint, typecheck, npm tree and build exit 0 | PASS |
| S2-37 | Architecture, schema, security and API documentation complete | Four design documents plus this record | PASS |
| S2-38 | Zero unauthorized paid API usage | No provider requests, no paid credits | PASS |
| S2-39 | No unauthorized later-stage functionality implemented | Inventory restricted to identity and setup | PASS |
| S2-40 | Stage 3 remains locked | Explicit owner gate, no Stage 3 work | PASS |
