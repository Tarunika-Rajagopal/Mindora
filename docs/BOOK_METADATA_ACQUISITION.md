# Book metadata acquisition

## Sources and identity

Open Library is the active source. The Books API handles exact ISBN, search.json returns work and edition candidates, and the work editions endpoint lists alternatives. A work can have many editions. A saved UUID belongs to one reader and is independent of provider identifiers and temporary candidate IDs. The Google Books adapter is fixture-tested only. It is outside the runtime provider list and database origin constraint. No Google key is needed.

Search accepts a title, author, both, ISBN or work ID. ISBN checks remove spaces and hyphens, verify ISBN-10 or ISBN-13 checksums and store ISBN-13. A 979 number has no ISBN-10 equivalent. The exact lookup must confirm the requested ISBN. Multiple distinct valid ISBNs leave the canonical field empty with a warning. Missing values stay unknown. Raw publication and language values are retained alongside normalized fields.

Ranking considers exact ISBN and title, author match, title similarity, preferred language and completeness. Equal scores use a stable source and record ordering. Exact observations deduplicate. Conflicts on shared ISBN or source identity retain competing values and source IDs. The reader chooses one observation. The server saves that snapshot, including warnings, without merging claims. Manual records need only a title. Users can enter two records without identifiers. IDs with a known duplicate return 409.

## Operation and recovery

Use README startup and migration commands. The server reads METADATA_CACHE_SECONDS (1-1800, default 300) and optional OPEN_LIBRARY_CONTACT. Cache keys include owner, provider and normalized search parameters. Each process stores up to 128 positive results and 1024 tickets. Searches allow 30 attempts per reader per minute. A source has a 1.1-second minimum interval between uncached requests. Throttling and outages can extend this interval. Wait or use manual entry. Search again if a ticket expires or the server restarts. The browser requires the local backend and PostgreSQL even for manual entry.

HTTPX uses fixed HTTPS endpoints, no redirects, a 512 KiB response cap, a five-second connect timeout and eight-second I/O timeouts. The adapter checks elapsed time during streaming. Only Open Library links constructed from validated IDs are exposed for optional visits. No book text, downloads, files or rights are acquired.

## Reproduce the Edge checks

Start the private cluster and apply migrations as described in README. Build the frontend. From the root with the virtual environment active, run `python -m tests.browser_catalog`. In frontend run `.\node_modules\.bin\next.cmd start -H 127.0.0.1 -p 3000`. From another frontend shell run `node auth-check.mjs` and `node library-check.mjs`. The harness replaces only the external source transport. Authentication, HTTP routes, persistence and UI are real.

For a permitted public lookup, restart the harness with `python -m tests.browser_catalog --live` and run `node library-check.mjs --live` from frontend. This permits one lookup of 9780141439518 per harness process and a cached repeat. The screenshot stays under .local. Stop servers and the private cluster after testing. Use only synthetic test accounts. A provider outage can prevent live verification.
