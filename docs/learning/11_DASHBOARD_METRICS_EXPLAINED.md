# Dashboard numbers eppadi padikkanum?

/library → Reading dashboard → Refresh dashboard. frontend/app/library/dashboard.tsx current books IDs-a POST /api/v1/dashboard-ku anuppum. backend/dashboard.py dashboard deduplicate panni owner lock, latest plan and UTC asOf use pannum. summary ovvoru book-kum calculate pannum. Dashboard oru snapshot. Pudhu action apram refresh pannu.

|UI / value|Data + example|Meaning, enna seyyanum|
|---|---|---|
|As of, books, seconds recorded|Server snapshot timestamp, selected book count, sum of b.seconds. 600 + 300 = 900 s|Current library page dhaan. More books pona vera group. Stale-na refresh|
|Title, state, cue|Library title + recovery eligibility. Completed source, active/paused state, offer, days|Start, keep going, recap illa journey state. Inactive-na planner state check|
|Reading days|Unique effective claim dates. Mon 2 claims + Tue 1 = 2 days|Frequency. Streak illa. Consistency venumna small daily sessions|
|Seconds recorded|Claim duration sum. 10 print min + 45 active seconds → 645|Reported and estimated mix. Timer open duration direct total illa. Zero seconds-na pages zero-nu artham illa|
|Planned sessions|Latest plan slots for that book. 3 slots → 3|Targets. Inga future and past slots separate completion rate illa. Workload adhigam-na revise|
|Sessions ended|study_sessions last state ended count. 2 ended, 1 cancelled → 2|Closed sessions. Active, paused, cancelled count aagaadhu. Mudichitu End session|
|Print|Confirmed physical ranges + verified printed mappings. 1–3, 3–5 → 5 unique|Printed total unknown-na bar illa. Double count avoid pannu|
|File bar|Document stamp match coverage. 5/7 units → about 71%. PDF pages / EPUB sections|Different files sum panni mastery sollaadhe. Unavailable-na document reopen|
|Live sessions|Latest state active. One paused + one active → 1|Pause or end consciously|
|Notes and highlights|Current annotations grouped by anchor kind. 2 notes + 1 bookmark → notes 2|Bookmark thani. Count high-na understanding guarantee illa. Useful concept tag podu|
|Assessment history|quiz_attempts length including unscored. Correct, Missed, Unscored date-wise|3 attempts-la skip 1-na scored denominator 2. Misses-ku Reassess|
|Explanations|teachbacks length, recall matched/missed and application label|Recall right-aanaalum action explanation partial aagalaam. Reason add pannu|
|Learning and revision|Learning concepts per covered document, FSRS projection. due timestamp irundhu asOf-kku mun illa equal-na ready|3 cards-la 2 due → 2 due. New unscheduled term review queue-la varalaam, dashboard due count-la illa|
|Estimated recall|Math.round(estimate × 100). 0.734 → 73%. null → No recall estimate|Model projection. Low-na review pannu. High-na actual recall test pannu|
|Status and Review date|learning.summary result + FSRS next due browser local time|Repeated errors-na source revisit. Due time grade illa|
|Export this page as JSON|Loaded report browser Blob download|Snapshot-la extra fields gapDays, activeSeconds irukkalaam. Public-aa share pannaadhe|

Dashboard-la progress bars irukku. Interactive knowledge graph reader-kulla. General IQ, exam pass probability, overall scientific learning score inga illa. Count measured against stored entries. Time un input depend aagum. Recommendations rule-based. Long-term educational benefit validate pannala. tests/test_dashboard.py, test_memory.py, test_learning.py and frontend/dashboard-check.mjs paaru.
