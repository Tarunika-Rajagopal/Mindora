# Local reader evaluation

Run python -m tests.evaluate_reading at repository root, python -m pytest -q tests/test_reading.py -s --tb=short with the test database, then node reading-check.mjs from frontend against the local test application with ingestion worker. Browser setup follows README. Inputs are self-created and synthetic. Browser tests use real reader routes, PostgreSQL and Edge. Catalog responses use local test fixtures.

## Expected versus observed

| Sample and independent expectation | Observed |
|---|---|
| Three mixed pages including front matter, labelled page and rotated scan, one native and one scan | 5/5 PNG signatures and correct totals. Edge decoded the mixed file and a separate one-page excerpt |
| One reflowable EPUB with reversed manifest, two spine sections a then b, active script excluded | 2/2 in order, English and Tamil passages displayed, hidden script absent |
| Broken and password-protected PDFs | 2/2 rejected |
| River edition A, file 2 → printed 1, physical 1–2 | 2 unique of 3, 66.66%, one remaining, unchanged after dropped response retry |
| River edition B, separate one-page excerpt with no mapping | Edition confirmation required. File 100%, printed zero. Wrong edition refused, zero wrong merges |
| Withdraw A physical report | One unique, two remaining, revised plan offset one |
| Reopen after logout | Both positions recovered, including the exact EPUB passage. Separate authenticated context returned both units |
| Concurrent position writes and concurrent duplicate claim | One 409 on competing positions, one replay on duplicate UUID, no extra credit |
| Known 40 pages, unknown extent and gapped claims | 15 unique leaves 25, unknown percentage null, withdrawal leaves nine with zero prefix |
| 14 invalid claim shapes, altered stamp and cross-user requests | Validation cases passed, stale write rejected, zero observed isolation violations |
| Five pace cases and short digital sample | Expected integer rates or unavailable, 120 seconds for one digital unit gives 30/hour |
| Shared plan, ten units plus one | Prefix five leaves five plus one. Stale confirmation rejected, infeasible preview left version intact |

For each ordered triple of the 21 nonempty inclusive spans over six pages, construct a Python set of individual pages independently. Compare missing set, count, remaining, first gap and completion within 0.01 percentage point. All 9,261 agreed including full coverage, adjacency, rereads and gaps.

## Timing and limits

Local sample in ms for the three mixed renders was 665.67, 991.72 and 610.83. Native took 552.82 and scan 539.00. A browser run opened PDF in 941 ms and EPUB in 83 ms. A database-backed claim took 25.76 ms in the focused suite. These are individual wall-clock observations with process startup and local load variation. No population, throughput, universal support or comprehension inference. Viewports and isolated contexts simulate devices. Real hardware, arbitrary fonts, complex layouts and long books remain unverified.
