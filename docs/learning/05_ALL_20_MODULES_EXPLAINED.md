# 20 modules — oru feature innoru feature-kku eppadi help pannum?

Ella UI paths-um /library-la start. Local-na already installed backend + DB + worker thevaiyaana idathula running irukkanum. Internet cut aana standalone offline app illa. Module links data dependency-a kaattum, direct API-to-API call-nu artham illa. Test references historical suite-ku.

## M01 — BOOK MOTIVATION ENGINE

- **Edhukku?** Padikka start panna reason illa.
- **Enga, enna input?** Start with a title or concept → Concept water → Explore locally.
- **Processing, output, connection** — Goal-based template, source label → motivation → M05.
- **Example + limit** — Exam-ku benefit paaru. Inspiration personal guarantee illa.
- **Network** — Core local. Optional external model gate irukku.
- **Code and test** — backend/insights/core.py · tests/test_insights.py.

## M02 — ADAPTIVE READING PLANNER

- **Edhukku?** Deadline miss aagudhu.
- **Enga, enna input?** Reading planner → 7 units, 20 min/day → Preview plan.
- **Processing, output, connection** — Pace + calendar capacity allocation → slots → M03.
- **Example + limit** — 12 pages/hour-na page-ku 5 min. Estimated time dhaan.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/planner/engine.py · tests/test_planner.py.

## M03 — MULTI-BOOK JOURNEY MANAGER

- **Edhukku?** Rendu books same time compete pannum.
- **Enga, enna input?** Add saved book twice, priority, state, Preview revision → Confirm plan.
- **Processing, output, connection** — All jobs share daily capacity, version signature → M02/M15.
- **Example + limit** — Exam week-la oru book paused set pannu. Preview save aagaadhu.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/planner/api.py · tests/test_planner.py.

## M04 — HYBRID BOOK INGESTION

- **Edhukku?** Metadata mattum vachu padikka mudiyadhu.
- **Enga, enna input?** Manual entry → River → Save book → Attach or verify files.
- **Processing, output, connection** — ISBN validation, worker PDF/EPUB parse, local OCR → M06.
- **Example + limit** — Lessons.pdf attach pannu. Search-ku Open Library optional. External OCR gated. 32 units limit.
- **Network** — Core local. Remote OCR and catalogue search optional.
- **Code and test** — backend/catalog/domain.py, backend/ingestion/extract.py · tests/test_catalog.py, tests/test_documents.py.

## M05 — GENRE INTELLIGENCE ENGINE

- **Edhukku?** Story-ku textbook maadhiri hint koduthaa spoiler.
- **Enga, enna input?** Why read this book? → Genre policy → Generate motivation.
- **Processing, output, connection** — Explicit labels, conflict checks, override → M02/M13.
- **Example + limit** — Mira story-ku Fiction. Title alone proof illa.
- **Network** — Core local. Optional external model gate irukku.
- **Code and test** — backend/insights/core.py · tests/test_insights.py.

## M06 — DIGITAL READING WORKSPACE

- **Edhukku?** Reading place marandhudum.
- **Enga, enna input?** Reading & progress → Read file → Next → Confirm page read.
- **Processing, output, connection** — Versioned position and unit rendering → M07/M11.
- **Example + limit** — Page 5 reopen. Zoom progress illa.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/reading/api.py, backend/study.py · tests/test_reading.py, tests/test_study.py.

## M07 — AI TEXT LEARNING ASSISTANT

- **Edhukku?** Answer book-la irukkaa?.
- **Enga, enna input?** Ask about this book → evidence → Where does water flow? → Ask question.
- **Processing, output, connection** — MiniLM + BM25 → verified source → M08.
- **Example + limit** — Water flows east. Limited evidence-na refuse. Optional backend LLM gated.
- **Network** — Core local. Optional external model gate irukku.
- **Code and test** — backend/tutor.py, backend/retrieval.py · tests/test_tutor.py.

## M08 — AI VOICE LEARNING ASSISTANT

- **Edhukku?** Pesina words thappa varalaam.
- **Enga, enna input?** Spoken language → clip → reviewed transcript → Use as question.
- **Processing, output, connection** — STT → user correction → M07. TTS answer-ku.
- **Example + limit** — Tamil water term verify pannu. Live recognition-ku Sarvam approval venum. Text fallback.
- **Network** — STT, translation, TTS live use-ku Sarvam. Clip preview local.
- **Code and test** — backend/voice.py, backend/speech.py · tests/test_voice.py.

## M09 — INTELLIGENT NOTES MANAGER

- **Edhukku?** Important lines marakkum.
- **Enga, enna input?** Reading notebook → Personal note + Concept → Save note.
- **Processing, output, connection** — Source anchor, revisions, matching → M07/M16.
- **Example + limit** — water tag use pannu. PDF-la page mark mattum.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/study.py · tests/test_study.py.

## M10 — PHYSICAL READING TRACKER

- **Edhukku?** Print progress manual-aa record pannanum.
- **Enga, enna input?** Record physical reading → 1 to 3 → Save physical reading.
- **Processing, output, connection** — Interval union → M02/M19.
- **Example + limit** — 2 to 4 overlap-na 4 unique. Self-report verify panna mudiyadhu.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/reading/api.py · tests/test_reading.py.

## M11 — ADAPTIVE QUIZ ENGINE

- **Edhukku?** Padichadhu purinjadhaa?.
- **Enga, enna input?** Reading checkpoint → Every 5 → Submit answer.
- **Processing, output, connection** — Source word omission + past scored results → M12.
- **Example + limit** — east vs west feedback. Tamil generation coverage poor.
- **Network** — Core local. Optional oral transcription separate.
- **Code and test** — backend/quiz.py · tests/test_quiz.py.

## M12 — COMPREHENSION AND KNOWLEDGE GAP ENGINE

- **Edhukku?** Orey thappu thirumba nadakkudhu.
- **Enga, enna input?** Understanding and gaps → Reassess term.
- **Processing, output, connection** — Last scored history → concept status → M14.
- **Example + limit** — Rendu misses repeated errors. Sample small.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/learning.py · tests/test_learning.py.

## M13 — SPOILER-SAFE FICTION ENGINE

- **Edhukku?** Climax reveal aagakoodaadhu.
- **Enga, enna input?** Fiction policy → sequential confirms → Ask question.
- **Processing, output, connection** — Consecutive read boundary + saved position → M07/M12.
- **Example + limit** — 1,2,5 read-na gap thaandi story use panna koodaadhu. Narrative patterns limited.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/learning.py, backend/tutor.py · tests/test_learning.py, tests/test_tutor.py.

## M14 — PERSONALIZED MEMORY DIGITAL TWIN

- **Edhukku?** Eppo revise panna?.
- **Enga, enna input?** Recall practice → Review minutes → Plan review → Reveal → Good.
- **Processing, output, connection** — FSRS event replay → due, estimate → M19.
- **Example + limit** — water-ku 2 min. Scientific individual prediction prove pannala.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/memory.py · tests/test_memory.py.

## M15 — INTELLIGENT RESUME AND RECOVERY

- **Edhukku?** Gap apram restart kashtam.
- **Enga, enna input?** Active book Reading & progress → Resume saved position.
- **Processing, output, connection** — Gap eligibility + evidence recap → M06.
- **Example + limit** — 10-day break. Device voice illana audio illa.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/recovery.py · tests/test_recovery.py.

## M16 — PERSONAL KNOWLEDGE GRAPH

- **Edhukku?** Concepts connect pannanum.
- **Enga, enna input?** Personal knowledge graph → Find concept → node click.
- **Processing, output, connection** — NetworkX evidence links → M12/M14.
- **Example + limit** — Roots require water line paaru. Exact parser match illana edge guarantee illa.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/graph.py · tests/test_graph.py.

## M17 — KNOWLEDGE-TO-ACTION ENGINE

- **Edhukku?** Book idea practical-aa use panna.
- **Enga, enna input?** Practice and teach-back → Daily life → Explain your choice.
- **Processing, output, connection** — Term, action, reason checks → M18.
- **Example + limit** — Water flow test explain pannu. Code run pannaadhu.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/practice.py · tests/test_practice.py.

## M18 — FINAL ASSESSMENT AND TEACH-BACK

- **Edhukku?** Final understanding explain panna.
- **Enga, enna input?** Remaining zero → Start optional final review → Confirm and assess.
- **Processing, output, connection** — Recall key + explanation rubric → M19.
- **Example + limit** — flows fill pannu. Oral transcript manual.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/practice.py · tests/test_practice.py.

## M19 — PROGRESS AND MOTIVATION DASHBOARD

- **Edhukku?** Progress ore place-la paakka.
- **Enga, enna input?** Reading dashboard → Refresh dashboard.
- **Processing, output, connection** — Current book IDs owner filter + aggregates → M20-oda same journey signals.
- **Example + limit** — 7/7 vs quiz mistakes compare. Current page mattum.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/dashboard.py · tests/test_dashboard.py.

## M20 — AUTONOMOUS ORCHESTRATOR AND VALIDATOR

- **Edhukku?** Next enna seyyanum?.
- **Enga, enna input?** Open file → Suggest next action.
- **Processing, output, connection** — Guarded dispatch, replay ID, audit → M15/M14/M11.
- **Example + limit** — Gap-na resume suggestion. Process-local provider health, unlimited agent illa.
- **Network** — Core local. Sarvam compulsory illa.
- **Code and test** — backend/gateway.py, backend/transport.py · tests/test_gateway.py, tests/test_insights.py.
