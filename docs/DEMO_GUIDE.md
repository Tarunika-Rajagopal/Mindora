# A reader returns to River

Use the [narrated walkthrough](../demo/BIBLION.mp4), [presentation](../demo/BIBLION.pdf) and [stage scripts](HACKATHON_PITCH.md). The 194-second walkthrough uses 15 actual UI screenshots in a 16-scene sequence with synthetic English narration. It is an edited still-screen video, not a continuous screen recording or a new live speech request. Captions and narration appear together in [the HTML storyboard](../demo/storyboard.html). The small original lesson and simulated history do not represent real readers.

## Rehearse

Follow README through the production build. In two terminals from the extracted root use the first two lines below in each, then run the appropriate process. Use the third terminal for Next. Do not launch the development API alongside the demo API.

```powershell
$env:APP_ENV='test'
$env:AKSHAR_SPENDING='disabled'
# API terminal
.\.venv\Scripts\python.exe -m tests.browser_catalog --speech-replay
# Worker terminal
.\.venv\Scripts\python.exe -m backend.ingestion.worker
# Frontend terminal
Set-Location frontend
.\node_modules\.bin\next.cmd start -H 127.0.0.1 -p 3000
```

From another terminal open frontend and run `node demo.mjs` in a working copy. This creates a random example.org test account, captures the screens again and overwrites demo/screens in that copy. Keep the packaged originals for checksum checks. The harness requires the test readiness header. It uses the real API and database for the journey, creates the book, uploads Lessons.pdf through the browser and seeds the saved location and dated reading claims via authenticated endpoints. The ten-day gap is simulated. Normal progress requires confirmation. No real email or fixed login is needed. For interactive demonstration register a new demo account at http://127.0.0.1:3000/register.

## Screen inventory and speaking order

1. [A reader returns](../demo/screens/10-return.png) — What did I read ten days ago?
2. [A reason to start](../demo/screens/01-motivation.png) — A goal for this book
3. [Reading evidence](../demo/screens/02-reader.png) — Five confirmed pages
4. [Notebook](../demo/screens/03-notebook.png) — A question worth saving
5. [Ask the book](../demo/screens/04-evidence.png) — Which way does water flow?
6. [A limit on answers](../demo/screens/05-gap.png) — When the book is silent
7. [Reading checkpoint](../demo/screens/06-checkpoint.png) — A mistake becomes a review prompt
8. [Understanding](../demo/screens/07-learning.png) — One miss is a clue
9. [Recall practice](../demo/screens/08-memory.png) — A review date I can act on
10. [Concept map](../demo/screens/09-graph.png) — Why roots connect to water
11. [Returning reader](../demo/screens/10-return.png) — A voluntary restart
12. [Orchestration](../demo/screens/11-action.png) — The next action stays optional
13. [Apply an idea](../demo/screens/12-teach.png) — How would you test the claim?
14. [Teach-back](../demo/screens/13-feedback.png) — What did the answer show?
15. [Reading dashboard](../demo/screens/14-dashboard.png) — A record I can inspect
16. [What to verify next](../demo/screens/15-mobile.png) — From a page to a decision

For a manual run choose Library, Manual entry, River, edition A, seven pages. Open Why read this book, enter a water and plants goal and select Science. Attach demo/fixtures/stage7/Lessons.pdf with local permission. Confirm pages 1–5 and open page five. Save the roots question. Ask where water flows, open its citation and try the France question. Answer west to demonstrate a gap, then set a two-minute review, reveal water and rate it. Inspect the roots edge. Use the automated dated fixture for recovery. Complete the remaining units and show the optional final review. Restore “flows” and give a reason for your practical choice. Compare exact recall with the heuristic feedback. Refresh and export the dashboard.

Additional verified branches use the matching frontend scripts. Use insight-check for title and genre policies, planner-check for shared capacity and revised plans, reading-check for overlap, reconnect and PDF/EPUB positions, study-check for sessions and exact EPUB highlights, voice-check for prerecorded mixed-language correction, tutor-check for citations and absence of evidence, quiz-check for skipping and answering, recovery-check for local speech and workflow-check for retry after lost response. test_learning and test_graph separately verify unread narrative boundaries. This combined coverage spans separate accounts and controlled cases. No claim that a single uninterrupted take covers every branch.

## Fallbacks

- No internet or provider outage — use installed local weights and the prepared lesson. Identify metadata and speech replay explicitly. Never enable live paid calls during a demo.
- No microphone or compatible voice — type the exact question and show transcript correction in the labeled recording.
- Slow extraction — switch to a previously processed synthetic book. Never claim an unfinished upload succeeded.
- Browser failure — open the PDF or MP4. Database failure — show the last export and reconnect only after readiness returns.
- Unexpected output — inspect the cited sentence, use the text fallback or report insufficient evidence. For a lost write response retry the same ID.
- Finish by stopping the local processes. Keep the private database directory out of any archive.
