# Controlled Stage 8 checks

Run python -m pytest -q tests/test_study.py and the full suite from the repository root. Use the README test browser setup with python -m tests.evaluate_reading to generate fixtures and node study-check.mjs from frontend. Edge uses the production UI, test database, local catalog fixture server and extraction worker. No provider quality measurement.

| Independent fixture | Expected and observed |
|---|---|
| Active 0–30, paused 30–60, active 60–75 | 45 active, 30 paused, zero interrupted |
| Last heartbeat at 20, inspect at 160 | 110 active and 50 interrupted |
| API 30 active, 10 paused, 100 disconnected, 5 resumed | 125 active, 10 paused, 10 interrupted |
| One 4-minute physical claim posted twice | One linked event, four reported minutes, two unique pages |
| Simultaneous pauses | One 200 and one stale 409 |
| Two related wordings, unrelated pair and empty pair | 4/4 development cases matched expected flags |
| Raster and EPUB anchors | Both reject forged text and changed stamp. Both become historical after removal |
| Browser edit and export | Downloaded JSON body Spaced review. Deletion left Repetition strengthens memory intact |
| Browser restoration | Selected Water restored after reload. Separate PDF page mark and bookmark persisted |

Eight new tests passed. Initial delete test exposed forbidden query parameters. Revision now travels in the path. Browser harness corrected its edit selector and browser global. Evidence screenshots are ignored at .local/stage7/study-mobile.png and .local/stage7/study-desktop.png. Single engine, synthetic fixtures and injected time only. No untouched semantic benchmark or multilingual paraphrase guarantee.
