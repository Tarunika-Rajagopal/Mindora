# Identity policy and focused threat model

Registration normalizes email, validates sizes and hashes before an atomic insert with conflict handling. Known and unknown accounts receive the same registration acknowledgement. A valid login creates a fresh 32-random-byte URL-safe token. Its SHA-256 digest is indexed. Only the browser receives the reusable value via Set-Cookie. The digest is for high-entropy random tokens only. Password hashing uses Argon2id, 65,536 KiB, three iterations, parallelism one and independent library salts. Spaces are preserved, all-whitespace passwords rejected. Tune costs and concurrent work against real deployment hardware. No password recovery, email verification, OAuth or MFA is active.

Default absolute lifetime is 28,800 seconds, configurable from 60 to 86,400. The server checks database time, revocation and active status for each protected request. Login rotates a presented same-owner session. Logout revokes the current row and expires the browser cookie. Cookies use Path=/, HttpOnly, SameSite=Lax and no Domain. Local biblion_local is HTTP-only development on 127.0.0.1. Production requires APP_ENV=production, an exact HTTPS origin with no trailing slash, a private postgresql+psycopg DATABASE_URL using sslmode=verify-full and appropriate runtime role. It sets Secure and the __Host-biblion cookie name. Deployment must terminate HTTPS, isolate backend traffic, filter Host, strip untrusted proxy headers, restrict logs and verify database grants. No live production deployment was tested.

POST requests require matching Origin, JSON and X-Biblion-Request: 1. No CORS access granted. Eight validated credential submissions per normalized address and 60 per direct network peer in a 60-second window across registration and login. Maximum 4096 active buckets per process. Requests rejected before credential processing need separate infrastructure limits in production. No localStorage or sessionStorage credentials.

| Threat and component | Control | Evidence | Remaining risk |
|---|---|---|---|
| Bypass of protected API | Active account joined to live session | owner and expiration tests | Future endpoints must use the dependency |
| Stolen browser credential | HttpOnly host cookie, no-store, production Secure | rotation test and browser document.cookie check | A captured token can be replayed until revoked or expired |
| Session fixation at login | Fresh opaque token and same-owner prior revocation | rotation rejects previous token | Other devices keep independent sessions |
| Repeated password attempts | Per-email and direct-peer fixed windows | throttle reaches 429 | Process restart clears counters, shared proxy bucket may affect other users |
| Account discovery via login | Dummy Argon2 verification, identical error and duplicate registration response | owner and concurrent registration tests | Timing and rate limits can still leak signals |
| Password disclosure in storage | Salted Argon2id, no hash fields returned | salt, storage and response shape tests | Database theft permits offline guessing |
| Cross-account identity selection | Session join and ownership-scoped updates, no ID input | two users, spoofed query/header/body and surviving B session | SQL runtime can read both tables if compromised |
| SQL injection in input | Bound SQLAlchemy values and validated email | invalid input and apostrophe name round trip | Review new raw SQL separately |
| XSS via names or errors | React renders text, fixed error copy, no HTML injection | JSX review and browser rendering | No comprehensive CSP or XSS audit |
| Cross-site POST | Exact Origin plus custom header, JSON and SameSite | missing/wrong headers denied, current session survives | Same-origin script compromise remains possible |
| Overbroad CORS | No cross-origin grants, reject wrong Origin | CSRF test checks missing allow-origin | External reverse proxies need review |
| Secret exposure in logs | Only generated ID/status, hidden SQL parameters, access log off | caplog and source review | External proxies and OS diagnostics outside scope |
| Privilege escalation by app role | No role membership, DDL or administration | runtime permissions and refused CREATE | Local OS owner holds both credentials |
| Unauthorized database access | SCRAM, loopback, restricted credential directory and CONNECT | runtime privileges on both DBs, ignored files | No defense against local administrator compromise |
| Wrong test database reset | Separate role, fixed target and live identity gate in Alembic | migration cycle and inventory comparison | Disposable data is intentionally lost on downgrade |

No external AI processing is enabled. Any future book or learning disclosure requires permission, minimization, authorized source spans and owner-scoped access. Logs must never include request bodies, account identifiers, cookies, credentials or connection URLs. Do not enable SQL echo or proxy body logging.

Design references: [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), [session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) and [CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).

## Stage 3 library boundary

The principal supplies owner_id. Search tickets bind to the authenticated account and expire after 300 seconds. Foreign tickets and books return 404. Lists and detail queries filter by owner in Python. The runtime role can read all rows at the SQL level, so database credentials remain private and isolation depends on application predicates. No provider-supplied URL is fetched by the server. Open Library receives search parameters and an optional configured contact. Manual entry sends no provider request. Search caches and throttles are process-local. Do not assume a shared limit or stable tickets across workers.
