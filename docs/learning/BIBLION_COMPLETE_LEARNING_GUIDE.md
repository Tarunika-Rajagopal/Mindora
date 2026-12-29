# BIBLION complete learning guide

**Mudhala login ? account ? library.** Appuram River example use panni oru question-ku citation kandupidi. Adutha round-la quiz, revision, graph and teach-back try pannu. Ella code-um first day-la padikka thevai illa.

VS Code-la Ctrl+Shift+V press pannina Markdown preview varum. Diagram render aagala-na arrow order follow pannu. Keela links short chapters open pannum. Full text indha file-layum irukku. Sila screenshots-ku synthetic account and seeded history use pannirukkaanga. Sample data, personal user records illa.

## Padikka vendiya order

- [Website map — mudhala idha paaru](02_COMPLETE_WEBSITE_NAVIGATION.md)
- [BIBLION-na enna?](01_PROJECT_OVERVIEW_TANGLISH.md)
- [Page-by-page user manual](03_PAGE_BY_PAGE_USER_MANUAL.md)
- [Hands-on lab — River](09_COMPLETE_PRACTICAL_WALKTHROUGH.md)
- [7 reader situations — unakku match aagura path-a try pannu](10_REAL_LIFE_USER_SCENARIOS.md)
- [Dashboard numbers eppadi padikkanum?](11_DASHBOARD_METRICS_EXPLAINED.md)
- [Endha control enna seyyum?](04_BUTTON_AND_FEATURE_GUIDE.md)
- [20 modules — oru feature innoru feature-kku eppadi help pannum?](05_ALL_20_MODULES_EXPLAINED.md)
- [Oru click-oda full journey](12_TECHNICAL_ARCHITECTURE.md)
- [AI, maths, rules — edhu enga use aagudhu?](07_AI_AND_ALGORITHMS_EXPLAINED.md)
- [Sarvam AI — paid request eppo pogum?](08_SARVAM_INTEGRATION_EXPLAINED.md)
- [Python code eppadi padikkanum?](06_BACKEND_FUNCTIONS_EXPLAINED.md)
- [Problem vandha enna seyyanum?](15_LIMITATIONS_AND_TROUBLESHOOTING.md)
- [Judges munnadi demo eppadi nadathradhu?](13_LIVE_DEMONSTRATION_GUIDE.md)
- [Viva practice — 58 questions](14_TECHNICAL_VIVA_QA.md)

## Training verification

|Category|Discovered|Documented|Verified|Remaining gaps|
|---|---:|---:|---|---|
|Page routes|5|5|Next source + Edge|Fresh account and empty library responses mocked|
|Interactive JSX declarations|218|218|TypeScript syntax tree, component lines|Dynamic states, third-party controls individually click pannala|
|Functional modules|20|20|Registry headings + source/test links|Live dependencies separate|
|Stages|21|21|Scope titles|Historical reports, new certification illa|
|API paths / method pairs|48 / 52|48 / 52|OpenAPI snapshot and routing code|Every endpoint live call pannala|
|Database tables|18|18|Schema and models|DB content access pannala|
|Backend Python definitions|323|323|Static function index including nested, setup, migration helpers|Business logic detailed. Utility traces abbreviated. Runtime call graph illa|
|Viva|50 minimum|58|Evidence links checked|External viva panel illa|
|Screenshots|19|19|4 fresh + 15 existing|Stage 20 demo seeded history|
|Sarvam|6 use cases|6|Code and historical reports|Zero fresh paid requests. Live version compatibility unverified|

**Inspection note.** Normal port 3000 browser connect aagala. Separate clean build port 3045 use panni Edge-la GET-only session-la root, login, register, account, library, Search, Manual entry, My books paarthom. Browser API responses local sample fixtures. Personal DB access avoid panna backend login, writes, voice calls, model calls and paid checks repeat pannala. Historical 17 Edge runs and 239 backend passes fresh training tests illa. Original archive 365 payload files byte comparison-la unchanged. Roadmap untouched.

---

# Website map — mudhala idha paaru

Base URL [http://127.0.0.1:3000](http://127.0.0.1:3000). Idhu local machine address. Frontend run aaganum. Browser address bar-la 8000 kudutha API server dhaan, reader varaadhu.

|URL|Eppadi poganum|Enna seyyalaam|Login?|PDF / history?|Adutha idam|
|---|---|---|---|---|---|
|/|Base URL|Automatic redirect|Illa|Illa|/account, session illana /login|
|/login|Welcome back / Sign in link|Account access|Illa|Illa|/register illa /account|
|/register|Create an account|Pudhu profile|Illa|Illa|/login?registered=1|
|/account|Login success / Your account|Identity check, sign out|Aama|Illa|Open my library illa /login|
|/library|Open my library|Books, planning, study, assessment|Aama|Entry-ku illa|Your account, same-page panels|

```mermaid
flowchart TD
 Home["/"] --> A["/account"]
 A -->|session illa| L["/login"]
 L -->|Create an account| R["/register"]
 R --> L
 L -->|Sign in| A
 A -->|Open my library| B["/library"]
 B --> M["Search / Manual entry"]
 M --> C["My books"]
 C --> P["Reading planner"]
 C --> F["Attach or verify files"]
 C --> T["Reading & progress"]
 F --> T
 T --> N["Notebook + Ask about this book"]
 T --> Q["Open file + confirmed reading"]
 Q --> K["Reading checkpoint"]
 K --> G["Gaps / Graph / Recall"]
 Q --> V["Practice and teach-back"]
 V -->|remaining zero| Z["Optional final review"]
 B --> D["Reading dashboard"]
 D --> T
```

## Library-kulla enga thedanum?

|Area|Open panna|Required state|Output|
|---|---|---|---|
|Idea|Start with a title or concept|Book save thevai illa|Exploration|
|Plan|Reading planner|Saved book, workload, time|Versioned schedule|
|Report|Reading dashboard → Refresh dashboard|Current books list|Cards, history, JSON|
|Edition|My books → Edition details|Saved record|Author, identifiers, source|
|Goal|Why read this book?|Saved book|Motivation, genre policy|
|Files|Attach or verify files|Permission|Processing status, preview|
|Paper|Reading & progress → Record physical reading|Correct edition|Page ranges|
|Digital|Reading & progress → Read [filename]|Eligible PDF/EPUB|Position, unit controls|
|Notes|Reading notebook|Open document illa print anchor|Saved entries|
|Tutor|Ask about this book|Read evidence illa valid selected note/quote|Citation illa evidence gap|
|Checkpoint|Read file → Reading checkpoint|Confirmed reliable content, interval|Question, feedback|
|NextAction|Open file → Suggest next action|Eligible active journey|One suggestion|
|Practice|Practice and teach-back|Usable source, final-ku remaining zero|Feedback|
|Map|Personal knowledge graph|Extractable concepts|Nodes, connections|
|Revision|Recall practice|Eligible concepts + time|Due queue|
|Learning|Understanding and gaps|Evidence, attempts for status|Timeline / concepts|
|Return|Reading & progress|Active journey, 7+ day gap|Recap, optional resume|

NextAction, Practice, Graph, Recall, Learning ellam checkpoint-kku keezha sibling components. Quiz summary expand pannina dhaan ellam varumnu compulsory illa. /dashboard, /quiz, /settings nu direct URL illa. Library mode change pannina URL adhe dhaan. Header book drawing-ku click action illa.

---

# BIBLION-na enna?

Nee exam-ku 7 page lesson padikkura. Innaiku page 5-la niruthina. Adutha vaaram “enga niruthinen, endha answer thappu, edha revise pannanum?” nu moonu kelvi varum. BIBLION moonukkum thani data use pannum. Position bookmark maadhiri. Progress nee confirm panna range. Understanding quiz response-la irundhu varum. Recall future-la nyabagam irukka chance-nu model estimate.

**First exercise** — [website map](02_COMPLETE_WEBSITE_NAVIGATION.md) paaru. [Actual practice](09_COMPLETE_PRACTICAL_WALKTHROUGH.md) follow pannu. Indha guide padikka login panna thevai illa.

|Term|Simple meaning|
|---|---|
|Frontend|Nee paakkura form, button, result|
|Backend|Un request sariyaa, unakku access irukkaa-nu check panni process pannura Python|
|API|Browser-um backend-um agree panna message format, address|
|Database|Reload pannalum data retain panna PostgreSQL tables|
|Metadata|Book pathi details. Actual page text idhula irukkaadhu|
|Evidence|Answer verify panna original passage / source|
|Heuristic|Approximate rule. Scientific proof illa|
|Local|Machine-la services run aaganum. Internet illaamalum installed model use pannalaam|
|Replay|Munnadi record panna sample response. Ippo provider call nadakkala|

## 21 stages — build order, menu order illa

|Stage|Frozen title|Nee purinjukka vendiyadhu|
|---|---|---|
| 0 | Project Scope Freeze | scope freeze, 78 FR + 40 NFR |
| 1 | Repository Audit and Environment Setup | tools, dependencies |
| 2 | System Architecture, Authentication and Database | session safety |
| 3 | Book Metadata Acquisition | manual edition |
| 4 | Hybrid Document Ingestion | file processing |
| 5 | Book Motivation and Genre Intelligence | goal, policy |
| 6 | Adaptive Single-Book and Multi-Book Planner | daily schedule |
| 7 | Digital Reader and Physical Reading Tracker | position, print |
| 8 | Notes, Highlights and Session Management | anchors, session |
| 9 | RAG and AI Text Reading Assistant | evidence Q&A |
| 10 | Multilingual AI Voice Assistant | voice consent |
| 11 | Adaptive Quiz Engine | checkpoint |
| 12 | Comprehension, Knowledge Gaps and Spoiler Safety | mistake patterns |
| 13 | Personalized Memory Digital Twin | review interval |
| 14 | Personal Knowledge Graph | concept edges |
| 15 | Intelligent Resume and Book Recovery | gap recap |
| 16 | Knowledge Application and Final Assessment | teach-back |
| 17 | Final Reading Intelligence Dashboard | progress report |
| 18 | Autonomous Orchestration and API Gateway | guarded suggestion |
| 19 | Complete Testing, Security and Robustness | tests, risk |
| 20 | Hackathon Packaging and Final Demonstration | demo, local certification |

[Scope](../../PROJECT_SCOPE.md) · [Requirements](../../REQUIREMENTS.md) · [Registry](../../MODULE_REGISTRY.md) · [Acceptance](../../ACCEPTANCE_CRITERIA.md) · [Certification](../FINAL_CERTIFICATION.md). 20 modules. FR-M04-003 manual record Stage 3-la, same record-ku file link Stage 4-la. Local certification historical evidence. Indha training exercise-la paid call, DB write, migration, app edit edhuvum pannala.

---

# Page-by-page user manual

Indha four screenshots separate Edge run-la actual frontend render pannadhu. Account, Library response browser-la sample data use pannadhu. Login request send pannala. Header-la book icon decoration mattum. API server-kku billing call illa.

## Home `/`

**1. Idhu enna page?**  
Redirect mattum pannura entry point

**2. Edhukku?**  
Login already irundha direct account paakkalaam

**3. Eppadi open panradhu?**  
Browser-la base URL type pannu

**4. Enna theriyum?**  
Permanent home card edhuvum illa

**5. Enna seyyalaam?**  
Correct destination-ku pogalaam

**6. Step by step**  
Enter press pannu. Address /account aagum. Session illana /login varum

**7. Ulla enna nadakkum?**  
Next.js Home → redirect → AccountPage session check

**8. Real example**  
Nethu login pannirundha session innum valid-aa nu check aagum

**9. Error vandha?**  
Connection refused-na frontend running-aa paaru. Session error-na account Retry

**10. Technical implementation**  
frontend/app/page.tsx Home → next/navigation redirect. Root-ku DB/API illa. Adutha auth check routes.py. frontend/auth-check.mjs

**11. Current limits**  
Landing marketing page illa

## Login `/login`

![Login `/login`](screens/login.png)

**1. Idhu enna page?**  
Welcome back screen

**2. Edhukku?**  
Un notes vera reader-ku theriyakoodaadhu

**3. Eppadi open panradhu?**  
/login open pannu illa Sign in link use pannu

**4. Enna theriyum?**  
Logo, Email address, Password, Sign in, Create an account. registered=1-na Registration request received status

**5. Enna seyyalaam?**  
Existing account verify illa registration open

**6. Step by step**  
Email address-la registered email, Password-la un private passphrase type pannu. Sign in oru murai click pannu. Please wait… mudinju Your account varanum. Pudhu reader-na Create an account click pannu

**7. Ulla enna nadakkum?**  
Credentials.submit → auth → POST /api/v1/auth/login → identity.login → password hash check → auth_sessions → cookie → /account

**8. Real example**  
Shared laptop-la account details unnodadhaa confirm pannu

**9. Error vandha?**  
401-na email/password verify. 429-na oru minute wait. Service unreachable-na backend check. Password chat-la share pannaadhe

**10. Technical implementation**  
frontend/app/login/page.tsx Login, credentials.tsx Credentials, api.ts auth. backend/routes.py login, identity.py login, security.py verify. Argon2, users + auth_sessions. tests/test_identity.py

**11. Current limits**  
Forgot password / social login control illa

## Register `/register`

![Register `/register`](screens/register.png)

**1. Idhu enna page?**  
First account form

**2. Edhukku?**  
Library-ku unique owner create panna

**3. Eppadi open panradhu?**  
Login → Create an account

**4. Enna theriyum?**  
Display name, Email address, Password, hint, Create account, Sign in

**5. Enna seyyalaam?**  
Registration request anuppalaam

**6. Step by step**  
Display name 80 characters-kulla. Valid email and 15–256 character private passphrase use pannu. Create account → login status → Sign in separately

**7. Ulla enna nadakkum?**  
Credentials register mode → POST /api/v1/auth/register → validation → identity.register → users hash → HTTP 202 → /login?registered=1

**8. Real example**  
Demo reader nu display name kudukkalaam. Approved test environment-la mattum practice pannu

**9. Error vandha?**  
Blank required field browser stop pannum. 422-na name, email, password length correct pannu. Account already irundha login try pannu

**10. Technical implementation**  
frontend/app/register/page.tsx Register, credentials.tsx submit. backend/routes.py register, contracts.py, identity.py register, users. tests/test_identity.py

**11. Current limits**  
Request received message automatic login illa. Existing email pathi guarantee kudukkaadhu

## Account `/account`

![Account `/account`](screens/account.png)

**1. Idhu enna page?**  
Session identity page

**2. Edhukku?**  
Wrong account-la progress save aagama irukka

**3. Eppadi open panradhu?**  
Sign in success illa Library → Your account

**4. Enna theriyum?**  
Checking your session…, Your account, Display name, Email address, Open my library, Sign out. Error-na Retry

**5. Enna seyyalaam?**  
Identity paakkalaam, library open pannalaam, sign out pannalaam

**6. Step by step**  
Name verify → Open my library. Mudincha apram Your account → Sign out → login screen confirm pannu

**7. Ulla enna nadakkum?**  
GET /api/v1/auth/me → current → authenticate → session lookup. POST /api/v1/auth/logout → revoke → login

**8. Real example**  
Friend laptop-la use pannitu sign out pannu

**9. Error vandha?**  
401 automatic login. Retry page reload. Sign out could not be confirmed-na network restore panni thirumba try pannu

**10. Technical implementation**  
frontend/app/account/page.tsx AccountPage refresh/logout. backend/routes.py me/logout, identity.py authenticate/logout, repository.py principal/revoke. auth_sessions + users. frontend/auth-check.mjs

**11. Current limits**  
Profile edit, full deletion controls illa

## Library `/library`

![Library `/library`](screens/library.png)

**1. Idhu enna page?**  
BIBLION-oda main workspace

**2. Edhukku?**  
Orey book-ku plan, file, read status, evidence, revision connect panna

**3. Eppadi open panradhu?**  
Your account → Open my library

**4. Enna theriyum?**  
Your account link, Start with a title or concept, Reading dashboard, Reading planner, My books, Search, Manual entry. Card-la title, author, Edition details, motivation, document, reader panels. Empty state-na instructions varum

**5. Enna seyyalaam?**  
Search/save, upload/verify, plan, read, notes, tutor, quiz, graph, revision, practice, export

**6. Step by step**  
Manual entry → Title (required) River → Pages 7 → Save book. My books-la card paaru. Attach or verify files → Choose a document → permission tick → Upload document. Ready aana Reading & progress → Read Lessons.pdf. Keela irukkura [full click sequence](09_COMPLETE_PRACTICAL_WALKTHROUGH.md) follow pannu. [All controls](04_BUTTON_AND_FEATURE_GUIDE.md) label-wise lookup

**7. Ulla enna nadakkum?**  
Library state → client.ts catalog → GET /api/v1/library/books. POST /api/v1/library/books/manual → manual_entry → library_books. Book ID use panni related panels API call pannum. Dashboard fresh snapshot fetch pannum

**8. Real example**  
River-ku first five pages confirm pannitu water question kelu. Read scope-la answer irundha source varum

**9. Error vandha?**  
No results-na ISBN separate-aa search pannu. Offline-na Manual entry. Blank list load error-na Retry. Upload stuck-na worker. No citation-na valid text and confirmed pages check. Voice unavailable-na type pannu

**10. Technical implementation**  
frontend/app/library/page.tsx + adjacent panels. backend/catalog/api.py manual, catalog/library.py manual_entry, ingestion/api.py upload, reading/api.py record, tutor.py ask, quiz.py submit, dashboard.py summary. library_books, documents, reading_events, quiz_attempts. Open Library search optional. tests/test_catalog.py, frontend/library-check.mjs. Chapter 12-la full mapping

**11. Current limits**  
One page-la 24 saved books. Dashboard current list mattum. Print metadata irundhaale full text kidaikkaadhu

---

# Hands-on lab — River

[Original 7-page synthetic PDF](../../demo/fixtures/stage7/Lessons.pdf) use pannu. Idhu demo data. Inga screenshots previous Stage 20 Edge walkthrough-la capture pannadhu. Appo account synthetic, progress API-la seed pannadhu. Inga manual path sollirukken. Idhe outputs ellarukkum varanum-nu illa. Paid option edhuvum trigger panna vendaam.

## 1. Login screen

/login → Create an account. Display name-la Demo reader, un test email, unique long passphrase. Create account. Registration request received vandha Sign in. Already account irundha login mattum podhum. Indha steps nee seyyumbodhu test records create aagum.

## 2. Account

Your account-la name check → Open my library. Empty library normal. Existing personal account use pannaama approved practice account use pannu.

## 3. Idea

Start with a title or concept → Start from Concept → Book or idea-la Water cycle → Reading goal-la Learn how plants get water → Explore locally. Guidance varum. Idhu saved edition illa.

## 4. Book

Manual entry → Title (required) River, Edition A, Pages 7 → Save book. My books → Edition details-la verify. Authors, Categories pala values-na semicolon use pannu. Idhu namma synthetic lesson example. Real book-la actual title, edition, pages use pannu.

## 5. Alternative search

Search → Title illa Author → Find editions. ISBN use pannina matha rendu field blank. Edition details compare panni Add this edition. Other editions available-na compare pannu. Network thevai. Already River save pannina indha step skip.

## 6. Motivation

River card → Why read this book? → Reading goal (optional) Learn about water and plants → Genre policy Science → Generate motivation. Active policy, Supporting sources paaru. Review external option vendam.

![Stage 20 demo — Motivation](../../demo/screens/01-motivation.png)

## 7. Plan

Reading planner → Start date, Timezone → Set all days (minutes) 20 → Add saved book River → Physical pages, active, Total pages 7, Confirmed units before start 0, Target days 7, Units per hour 12. Or deadline use pannina Target days clear pannu. Include assessment and revision optional. Values verify panni confirmation tick → Preview plan. Feasible schedule mattum Confirm plan. Version history-la previous schedules irukkum.

## 8. File

My books → River → Attach or verify files → Choose a document → demo/fixtures/stage7/Lessons.pdf. Local permission irundha tick → Upload document → Refresh status. Verify extraction-la location, text sample, warnings paaru. Title/page mismatch irundha file-a verify pannitu mattum Confirm this edition. Review status-na whole location verify panni Save correction. PDF page index-um printed page-um vera irukkalaam.

## 9. Reader

Reading & progress → Read Lessons.pdf. Page 1 check. PDF-la Zoom in, Fit width, Go to page + Go use pannu. EPUB-na Chapter, Previous passage, Next passage. Page jump pannina middle pages automatic-aa complete aagaadhu.

![Stage 20 demo — Reader](../../demo/screens/02-reader.png)

## 10. Session

Reading notebook → Annotation source Open document → Start digital session. Break-na Pause session → Resume session. Mudinja End session. Cancel session-na cancelled state. Idhu timer, page confirmation separate.

## 11. Progress

Page 1 padi → Confirm page read → Next. Idhe maadhiri page 5 varaikkum ovvoru page-um confirm pannu. Include visible interaction time optional. Confirmed printed page correct mapping therinja mattum fill pannu. EPUB-la full section mudichitu Confirm whole section read.

## 12. Print alternative

Record physical reading → First printed page 1, Last printed page 3, Minutes 10, Reading date → edition checkbox → Save physical reading. Unmaiyila paper-la padicha mattum. Wrong range-na Review or correct claims → Withdraw claim → correct range save. Failed response-na Retry saved event. Discard pending request server save-a undo pannaadhu.

## 13. Notes

Reading notebook → Personal note-la How do roots get water? → Concept water → Save note. Saved entries count check. Add bookmark location save pannum. PDF-ku Mark PDF page. EPUB text select pannitu Save highlight. Paper-ku Printed page, Chapter reference, User-supplied quotation use pannu. Search notes and concepts-la water → Open mark. Edit note → Update note. Export JSON single entry mattum.

![Stage 20 demo — Notes](../../demo/screens/03-notebook.png)

## 14. Tutor

Ask about this book → Evidence Open document · read portions → Book question Where does water flow? → Explanation Exact evidence → Reply language English → Ask question. Answer kooda location and source text paathu Open citation click pannu. Selected note use pannina adhu reader evidence.

![Stage 20 demo — Tutor](../../demo/screens/04-evidence.png)

## 15. Boundary

What is the capital of France? nu adhe lesson-la kelu. Insufficient evidence vandha book-la support illa-nu artham. Clear answers screen history clear pannum. Fiction book-ku Fiction policy confirm panni beginning-la irundhu sequential-aa padi. Future scene evidence use panna koodaadhu.

![Stage 20 demo — Boundary](../../demo/screens/05-gap.png)

## 16. Voice

Spoken language Tamil + English select pannalaam. Record up to 14 seconds → Stop recording → local preview → Discard clip. Private audio record pannaadhe. Indha training-la Transcribe clip, Suggest translation, Prepare speech avoid pannu. Approved replay setup irundha Review transcript correct panni Use as question → Ask question. Save voice note separate. Text field-la manual-aa type pannina cost illa.

## 17. Quiz

Read file-kku keezha Reading checkpoint → Count Pages → Every 5 → Format Adaptive. Question ready-na Quiz answer type panni Submit answer. Missing word-ku exact source word venum. Demo-la west wrong answer use panni feedback kaattinaanga. Un prompt vera irundha blind-aa west poda vendaam. Skip question unscored.

![Stage 20 demo — Quiz](../../demo/screens/06-checkpoint.png)

## 18. Gaps

Understanding and gaps open pannu. Read passages illa Revealed scenes in reading order, concept evidence, possible gap paaru. Reassess [term] irundha click → short answer retry → Return to regular quiz.

![Stage 20 demo — Gaps](../../demo/screens/07-learning.png)

## 19. Revision

Recall practice → Review minutes 2 → Plan review. Suggested term water vandha answer mind-la sollu → Reveal water → evidence compare → Again / Hard / Good / Easy honest-aa select. Due time, estimated recall paaru. Mistake-na Undo latest rating. Empty queue-na due illa, time insufficient illa concepts illa.

![Stage 20 demo — Revision](../../demo/screens/08-memory.png)

## 20. Graph

Personal knowledge graph → Refresh graph → Find concept water → Graph book, Connection filter → Explore concept. Node click → Evidence references and related term buttons paaru. Update knowledge graph workflow action irundha refresh pannalaam.

![Stage 20 demo — Graph](../../demo/screens/09-graph.png)

## 21. Recovery

7+ days gap irukkura active journey-la Reading & progress open pannu. Recap check → Read recap locally illa Resume saved position. Not now dismiss pannum. New account-la instant recovery expect pannaadhe. Screenshot-la 10-day demo history seeded.

![Stage 20 demo — Recovery](../../demo/screens/10-return.png)

## 22. Next action

Suggest next action → recommendation text paaru. Recovery illa review illa checkpoint illa reading varalaam. Retry next action same pending operation. Dismiss request prompt-a dismiss pannum.

![Stage 20 demo — Next action](../../demo/screens/11-action.png)

## 23. Application

Practice and teach-back → Practice goal Daily life, Programming illa Reflection. Remaining units 6,7 um padi confirm pannu. Remaining zero aana Start optional final review varum. Missing word actual passage-la irundhu eduthu, Explain your choice-la oru action + reason type pannu. Demo prompt-ku flows and I would test the water direction because it flows east. Optional audio local playback mattum.

![Stage 20 demo — Application](../../demo/screens/12-teach.png)

## 24. Assessment

Confirm and assess → recall matched/missed, application result, follow-up compare pannu. Leave final review use pannalaam. Final review optional. Completion-ku grading compulsory illa.

![Stage 20 demo — Assessment](../../demo/screens/13-feedback.png)

## 25. Dashboard

Library top → Reading dashboard → Refresh dashboard → Assessment history, Learning and revision expand pannu. Export this page as JSON report save pannum. Export personal data irukkalaam. Current list maathina refresh pannu.

![Stage 20 demo — Dashboard](../../demo/screens/14-dashboard.png)

## 26. Phone and exit

Narrow screen-la scroll panni panels paaru. Session mudinja Your account → Sign out. Login screen vandha dhaan logout confirm.

![Stage 20 demo — Phone and exit](../../demo/screens/15-mobile.png)

---

# 7 reader situations — unakku match aagura path-a try pannu

Ella situation-um Sign in → Open my library-la aarambikkum. Saved book illana Manual entry use pannu. Example-la River, Lessons.pdf original demo fixtures. Practice panna test account mattum use pannu.

## A · Padikka interest varala — M01, M04, M05, M02

1. Start with a title or concept → Start from Concept → Book or idea-la water → Reading goal-la “Explain one science idea to a friend” → Explore locally.
2. Guidance-la first reading task paaru. Library-la book automatic-aa add aagala. Manual entry → Title River → Pages 7 → Save book.
3. My books → Why read this book? → Genre policy Science → Generate motivation. Goal-ku match aagura suggestion choose pannu.
4. Reading planner-la 20 minutes/day, 7 days → Preview plan. Possible-na Confirm plan. First day-la oru unit mudichaa podhum. Internet illana local idea path use pannu.

## B · Exam preparation — M04, M06, M07, M09, M11, M12

1. Permission irukkura short textbook section → Attach or verify files → Choose a document → local permission → Upload document → Refresh status → Verify extraction. 32 pages mela irukkura full textbook direct-aa support illa.
2. Reading & progress → Read Lessons.pdf → page 1, 2 padi. Ovvoru page-layum Confirm page read. Page 2-la Mark PDF page. Personal note-la “Sunlight enna role?” → Save note.
3. Ask about this book → Book question “What do plants use to produce food?” → Explanation Simple → Ask question. Page 2-la “Plants use sunlight to produce food.” irukku. Answer vandha Open citation-la verify. No evidence-na page status paaru.
4. Reading checkpoint → Count Pages → Every 2 → Short answer. Eligible question-ku Submit answer. Understanding and gaps → Reassess available-na try pannu. Word recall mattum exam readiness prove pannaadhu.

## C · Spoiler vendaam — M05, M06, M07, M13

1. Fiction edition save pannu. Why read this book? → Fiction → Generate motivation. Active policy verify pannu.
2. Read River.epub open pannu, first chapter padi. Next passage use panni mudichitu Confirm whole section read. Arrow click mattum claim illa.
3. Evidence-la Open document · read portions choose pannu. Ippo padicha scene-la character enna panninaanga-nu kelu. Reply source unit check pannu. Future scene mattum support irundha answer avoid aaganum.
4. Understanding and gaps → Revealed scenes in reading order paaru. Wrong book, wrong policy, self-written future note use panna indha test reliable illa.

## D · Mixed-language learner — M07, M08, M09

1. Open file → Ask about this book → Spoken language Tamil + English. Permission irundha local sample record → Stop recording → audio preview. Training-la Discard clip use pannu.
2. Approved speech replay setup-la mattum Transcribe clip → Review transcript. Water word thappa irundha manually correct pannu. Mixed mode-la Suggest translation disabled.
3. Use as question → Reply language Tamil illa English → Ask question. Save voice note separate. Provider disabled-na Book question field-la direct-aa type pannu. Audio draft automatic progress illa.

## E · Nyabagam nikka maattengudhu — M11, M12, M14, M19

1. Reading dashboard → Refresh dashboard → Learning and revision-la due count paaru. Book file open → Recall practice.
2. Review minutes 4 → Plan review. Time budget irundha maximum 2 terms. Reveal click panna mun answer sollu.
3. Fail-na Again, romba effort-na Hard, normal recall-na Good, sulabam-na Easy. Wrong click-na Undo latest rating. Next due time note pannu.
4. Empty queue-na available minutes, concepts, due date paaru. Quiz-la missed term-ku Reassess try pannu.

## F · Rendu vaaram gap — M03, M10, M15, M20

1. My books → correct edition → Reading & progress. Latest claim 14 days munnaadi, state active, incomplete-na recap offer expect pannalaam.
2. Recap evidence paaru. Device support irundha Read recap locally → Stop audio. Resume saved position irundha click pannu. Not now-na dismiss mattum.
3. Reading planner-la availability change pannitu Preview revision → Compare inputs and effects → Confirm plan. Paused-na Journey state active choose panni valid revision save pannu.
4. Suggest next action check pannu. Demo-ku history fabricate pannaadhe. Existing screenshot use pannu.

## G · Idea apply panna mudiyumaa? — M16, M17, M18, M19

1. Personal knowledge graph → Find concept water → Evidence references-la related source paaru.
2. Practice and teach-back → Daily life. Source prompt-la missing word fill pannu. Explain your choice-la “I would test water direction because the passage says it flows east” maadhiri decision + reason kudukkanum.
3. Confirm and assess → recall and application labels compare. Unlinked-na target term connect pannu. Partial-na action + reason add pannu.
4. Remaining zero-na Start optional final review. Reading dashboard → Refresh dashboard → Assessment history check pannu. Supported structure vandhaalum actual field experiment correct-aa nu human verify pannanum.

---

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

---

# Endha control enna seyyum?

Frontend/app/ kulla irukkura source line numbers. Library rows-ku library/ prefix serthu paaru. JSX-la oru declaration loop-la pala options-aa varalaam. Slash use panna labels state-ku etha maari varum. UI-na browser action. Backend column-la associated service irukku. Typing mattum server-ku save aagadhunu ninaichuko, sila dropdown changes preview reload pannum. Submit/confirm-ku munnaadi values verify pannu. Sarvam gate vandha paid consent kudukkaama cancel pannu. Detailed steps chapter 09-la irukku.

|Page|Button / feature + file line|Purpose / panel|How to use|Input / prerequisite|Expected output|Backend family|Dependency|
|---|---|---|---|---|---|---|---|
|Register|Display name · credentials.tsx:29|Input set panna|Enter|Demo reader|Form-la Demo reader|auth|Form / local|
|Login/Register|Email address · credentials.tsx:30|Input set panna|Enter|valid email|Form-la valid email|auth|Form / local|
|Login/Register|Password · credentials.tsx:31|Input set panna|Enter|15–256 chars|Form-la 15–256 chars|auth|Form / local|
|Login/Register|Sign in / Create account / Please wait... - credentials.tsx:34|Credentials / form submit|Click|Valid form fields|form submit|auth|Local app|
|Login/Register|Sign in / Create an account - credentials.tsx:37|Credentials / login/register maarum|Click|Credentials ready|login/register maarum|UI|Browser|
|Account|Open my library · account/page.tsx:49|AccountPage / Library pogum|Click|Signed in|Library pogum|auth|Local app|
|Account|Sign out · account/page.tsx:50|AccountPage / session mudiyum|Click|Active session|session mudiyum|auth|Local app|
|Account|Retry · account/page.tsx:51|AccountPage / account reload|Click|Account load fail|account reload|auth|Local app|
|Library|Reading dashboard · dashboard.tsx:22|Dashboard / report panel|Expand|—|report panel|dashboard|Local app|
|Library|Refresh dashboard / Retry dashboard / Updating... - dashboard.tsx:24|Dashboard / current list report varum|Click|Current books|current list report varum|dashboard|Local app|
|Library|Export this page as JSON · dashboard.tsx:26|Dashboard / JSON download|Click|Loaded report|JSON download|UI|Browser|
|Library|Assessment history [counts] - dashboard.tsx:35|Dashboard / attempt feedback|Expand|—|attempt feedback|UI|Browser|
|Library|Learning and revision [due count] - dashboard.tsx:38|Dashboard / due list|Expand|—|due list|UI|Browser|
|Library|Choose a document · documents.tsx:76|Input set panna|Choose file|PDF/EPUB/JPEG/PNG select|Form-la PDF/EPUB/JPEG/PNG select|documents|Form / local|
|Library|I have permission to store and process this file locally. No external sharing. · documents.tsx:77|Input set panna|Tick|local rights confirm|Form-la local rights confirm|documents|Form / local|
|Library|Upload document · documents.tsx:78|Panel / processing queue|Click|File + permission|processing queue|documents|Local app|
|Library|Refresh status · documents.tsx:82|Panel / job state|Click|Saved book|job state|documents|Local app|
|Library|Verify extraction · documents.tsx:88|Panel / unit preview|Click|Review / complete / confirm|unit preview|documents|Local app|
|Library|Cancel job · documents.tsx:89|Panel / job niruthum|Click|Queued / running|job niruthum|documents|Local app|
|Library|Retry locally · documents.tsx:90|Panel / local rerun|Click|Failed / cancelled, attempts < 3|local rerun|documents|Local app|
|Library|Delete file · documents.tsx:91|Panel / original + evidence delete|Click|File + confirmation|original + evidence delete|documents|Local app|
|Library|Download original · documents.tsx:93|Panel / file copy|Click|Owned file|file copy|documents|Local app|
|Library|Confirm this edition · documents.tsx:95|Panel / edition link verify|Click|Mismatch verified|edition link verify|documents|Local app|
|Library|[location, method, quality] - documents.tsx:98|Panel / unit details|Expand|—|unit details|UI|Browser|
|Library|Verified transcription of this entire location · documents.tsx:103|Input set panna|Enter|full correct text|Form-la full correct text|documents|Form / local|
|Library|Save correction · documents.tsx:104|Panel / correction save|Click|Whole location text|correction save|documents|Local app|
|Library|Consider external OCR · documents.tsx:107|Panel / consent details|Expand|—|consent details|UI|Browser|
|Library|Authorize one page · documents.tsx:110|Panel / one page external request|Click|Eligible unit + paid approval|one page external request|documents|Sarvam gate|
|Library|Attach or verify files / Close documents - documents.tsx:121|Documents / file panel|Click|Documents ready|file panel|documents|Local app|
|Library|Personal knowledge graph · graph.tsx:33|KnowledgeGraph / graph open|Expand|—|graph open|graph|Local app|
|Library|Refresh graph · graph.tsx:35|KnowledgeGraph / map refresh|Click|Open scope|map refresh|graph|Local app|
|Library|Find concept · graph.tsx:37|Input set panna|Enter|water search|Form-la water search|UI|Browser|
|Library|Graph book · graph.tsx:38|Input set panna|Select|book filter|Form-la book filter|UI|Browser|
|Library|Connection · graph.tsx:39|Input set panna|Select|edge filter|Form-la edge filter|UI|Browser|
|Library|Explore concept · graph.tsx:40|Input set panna|Select|concept focus|Form-la concept focus|UI|Browser|
|Library|ReactFlow · graph.tsx:42|KnowledgeGraph / node click, neighbour paarkka|Click|Visible node|node click, neighbour paarkka|UI|Browser|
|Library|Controls · graph.tsx:44|KnowledgeGraph / zoom, fit, interactivity|Click|KnowledgeGraph ready|zoom, fit, interactivity|UI|Browser|
|Library|Evidence references · graph.tsx:48|KnowledgeGraph / source IDs|Expand|—|source IDs|UI|Browser|
|Library|source → relation → target · graph.tsx:50|KnowledgeGraph / other node focus|Click|Neighbour link|other node focus|UI|Browser|
|Library|Why read this book? / Start with a title or concept - insights.tsx:47|Insights / idea / saved book panel|Click|Insights ready|idea / saved book panel|insights|Local app|
|Library|Start from · insights.tsx:54|Input set panna|Select|Title/Author/ISBN/Description/Concept|Form-la Title/Author/ISBN/Description/Concept|insights|Form / local|
|Library|Book or idea · insights.tsx:55|Input set panna|Enter|water|Form-la water|insights|Form / local|
|Library|Reading goal (optional) · insights.tsx:56|Input set panna|Enter|exam goal|Form-la exam goal|insights|Form / local|
|Library|Genre policy · insights.tsx:57|Input set panna|Select|Science / suggestion|Form-la Science / suggestion|insights|Form / local|
|Library|Generate motivation / Explore locally - insights.tsx:59|Insights / local guidance|Click|Idea or saved metadata|local guidance|insights|Local app|
|Library|Review external option · insights.tsx:61|Insights / external option review|Click|Paid approval|external option review|insights|Sarvam gate|
|Library|Supporting sources [count] - insights.tsx:82|Insights / source list|Expand|—|source list|UI|Browser|
|Library|Open Library [record] - page.tsx:29|BookInfo / provider record|Click|BookInfo ready|provider record|catalog|Open Library|
|Library|Edition details · page.tsx:32|BookInfo / edition metadata|Expand|—|edition metadata|UI|Browser|
|Library|View Open Library cover · page.tsx:41|BookInfo / cover link|Click|BookInfo ready|cover link|catalog|Open Library|
|Library|Your account · page.tsx:118|Library / account thirumba|Click|Library ready|account thirumba|UI|Browser|
|Library|My books / Search / Manual entry · page.tsx:124|Library / library view maarum|Click|Library ready|library view maarum|UI|Browser|
|Library|Title · page.tsx:128|Input set panna|Enter|search title|Form-la search title|books/search|Form / local|
|Library|Author · page.tsx:129|Input set panna|Enter|author query|Form-la author query|books/search|Form / local|
|Library|Or ISBN · page.tsx:130|Input set panna|Enter|ISBN thaniya|Form-la ISBN thaniya|books/search|Form / local|
|Library|Find editions · page.tsx:133|Library / candidate list|Click|Title, author or separate ISBN|candidate list|books/search|Open Library|
|Library|Title (required) · page.tsx:139|Input set panna|Enter|River|Form-la River|library/books/manual|Form / local|
|Library|Authors (separate with ;) · page.tsx:140|Input set panna|Enter|authors separate pannu|Form-la authors separate pannu|library/books/manual|Form / local|
|Library|ISBN · page.tsx:141|Input set panna|Enter|valid ISBN|Form-la valid ISBN|library/books/manual|Form / local|
|Library|Publisher · page.tsx:142|Input set panna|Enter|publisher name|Form-la publisher name|library/books/manual|Form / local|
|Library|Publication date · page.tsx:143|Input set panna|Enter|published date|Form-la published date|library/books/manual|Form / local|
|Library|Language · page.tsx:144|Input set panna|Enter|English|Form-la English|library/books/manual|Form / local|
|Library|Edition · page.tsx:145|Input set panna|Enter|A|Form-la A|library/books/manual|Form / local|
|Library|Pages · page.tsx:146|Input set panna|Enter|7|Form-la 7|library/books/manual|Form / local|
|Library|Categories (separate with ;) · page.tsx:147|Input set panna|Enter|Science|Form-la Science|library/books/manual|Form / local|
|Library|Save book · page.tsx:149|Library / private book save|Click|Title|private book save|library/books/manual|Local app|
|Library|Retry · page.tsx:154|Library / reload|Click|Library ready|reload|library/books|Local app|
|Library|Add this edition · page.tsx:165|Library / selected edition save|Click|Selected candidate|selected edition save|library/books|Local app|
|Library|Other editions · page.tsx:166|Library / same work variants|Click|Work ID|same work variants|books/search|Open Library|
|Library|Previous results · page.tsx:171|Library / mun results|Click|Library ready|mun results|books/search|Open Library|
|Library|More results · page.tsx:172|Library / adutha results|Click|Library ready|adutha results|books/search|Open Library|
|Library|Previous books · page.tsx:175|Library / mun books|Click|Library ready|mun books|library/books|Local app|
|Library|More books · page.tsx:176|Library / adutha books|Click|Library ready|adutha books|library/books|Local app|
|Library|Workload source · planner.tsx:40|Schedule / time basis|Expand|—|time basis|UI|Browser|
|Library|Reading planner · planner.tsx:78|Planner / plan editor|Click|Planner ready|plan editor|plans|Local app|
|Library|Confirmed plan [version] - planner.tsx:82|Planner / saved slots|Expand|—|saved slots|UI|Browser|
|Library|Version history · planner.tsx:83|Planner / past revisions|Expand|—|past revisions|UI|Browser|
|Library|Historical plan [version and reason] - planner.tsx:83|Planner / old schedule|Expand|—|old schedule|UI|Browser|
|Library|Older versions · planner.tsx:84|Planner / more history|Click|Older history|more history|plans|Local app|
|Library|Start date · planner.tsx:88|Input set panna|Enter|start date|Form-la start date|plans|Form / local|
|Library|Timezone · planner.tsx:89|Input set panna|Enter|local zone|Form-la local zone|plans|Form / local|
|Library|Suggest daily minutes from my deadlines · planner.tsx:90|Input set panna|Tick|deadline based minutes|Form-la deadline based minutes|plans|Form / local|
|Library|Set all days (minutes) · planner.tsx:91|Input set panna|Enter|daily 20|Form-la daily 20|plans|Form / local|
|Library|weekday · planner.tsx:93|Input set panna|Enter|weekday override|Form-la weekday override|plans|Form / local|
|Library|Skip a date · planner.tsx:94|Input set panna|Enter|holiday date|Form-la holiday date|plans|Form / local|
|Library|Exclude date · planner.tsx:95|Planner / zero capacity|Click|Selected date|zero capacity|plans|Local app|
|Library|Restore [date] - planner.tsx:96|Planner / date reset|Click|Planner ready|date reset|UI|Browser|
|Library|Add saved book · planner.tsx:97|Input set panna|Select|book choose|Form-la book choose|plans|Form / local|
|Library|Source · planner.tsx:105|Input set panna|Select|print/PDF/EPUB|Form-la print/PDF/EPUB|plans|Form / local|
|Library|Journey state · planner.tsx:106|Input set panna|Select|active/paused/completed/discontinued|Form-la active/paused/completed/discontinued|plans|Form / local|
|Library|Total pages / Last PDF file page / Last EPUB section - planner.tsx:107|Input set panna|Enter|last unit|Form-la last unit|plans|Form / local|
|Library|Confirmed units before start · planner.tsx:108|Input set panna|Enter|already read count|Form-la already read count|plans|Form / local|
|Library|Start this book (optional) · planner.tsx:109|Input set panna|Enter|specific start|Form-la specific start|plans|Form / local|
|Library|Target days · planner.tsx:110|Input set panna|Enter|7 days|Form-la 7 days|plans|Form / local|
|Library|Or deadline · planner.tsx:111|Input set panna|Enter|deadline date|Form-la deadline date|plans|Form / local|
|Library|Units per hour · planner.tsx:112|Input set panna|Enter|pace 12|Form-la pace 12|plans|Form / local|
|Library|Priority · planner.tsx:113|Input set panna|Select|High/Normal/Low|Form-la High/Normal/Low|plans|Form / local|
|Library|Include assessment and revision · planner.tsx:114|Input set panna|Tick|review time add|Form-la review time add|plans|Form / local|
|Library|Optional reader-reported pace sample · planner.tsx:115|Planner / pace form|Expand|—|pace form|UI|Browser|
|Library|Observed units · planner.tsx:116|Input set panna|Enter|sample count|Form-la sample count|plans|Form / local|
|Library|Observed minutes · planner.tsx:117|Input set panna|Enter|sample time|Form-la sample time|plans|Form / local|
|Library|Remove selection · planner.tsx:118|Planner / draft-la remove|Click|Planner ready|draft-la remove|UI|Browser|
|Library|Revision reason · planner.tsx:121|Input set panna|Enter|change reason|Form-la change reason|plans|Form / local|
|Library|I confirm the current positions and remaining daily availability. · planner.tsx:122|Input set panna|Tick|position + time verify|Form-la position + time verify|plans|Form / local|
|Library|Preview plan / Preview revision - planner.tsx:123|Planner / feasibility result|Click|Time + book + confirmation|feasibility result|plans|Local app|
|Library|Compare inputs and effects · planner.tsx:129|Planner / changes compare|Expand|—|changes compare|UI|Browser|
|Library|Confirm plan · planner.tsx:131|Planner / version save|Click|Valid signed preview|version save|plans|Local app|
|Library|Cancel preview · planner.tsx:132|Planner / preview close|Click|Planner ready|preview close|UI|Browser|
|Library|Practice and teach-back · practice.tsx:20|Practice / practice panel|Expand|—|practice panel|practice|Local app|
|Library|Reload practice · practice.tsx:23|Practice / fetch again|Click|Practice ready|fetch again|practice|Local app|
|Library|Start optional final review / Leave final review - practice.tsx:27|Practice / final toggle|Click|Remaining zero|final toggle|practice|Local app|
|Library|Practice goal · practice.tsx:28|Input set panna|Select|Daily life/Programming/Reflection|Form-la Daily life/Programming/Reflection|practice|Form / local|
|Library|Final / Practice history · practice.tsx:29|Practice / old feedback|Expand|—|old feedback|UI|Browser|
|Library|Missing word · practice.tsx:36|Input set panna|Enter|source word|Form-la source word|practice|Form / local|
|Library|Optional spoken explanation (local playback) · practice.tsx:38|Input set panna|Choose file|audio under 10 MB|Form-la audio under 10 MB|practice|Form / local|
|Library|audio · practice.tsx:39|Practice / play/pause|Play|Practice ready|play/pause|UI|Browser|
|Library|Confirmed transcript / Explain your choice - practice.tsx:40|Input set panna|Enter|reason type|Form-la reason type|practice|Form / local|
|Library|Confirm and assess · practice.tsx:42|Practice / rubric feedback|Click|Word + explanation|rubric feedback|practice|Local app|
|Library|Reading checkpoint / Quiz ready - quiz.tsx:36|Quiz / checkpoint panel|Expand|—|checkpoint panel|quiz|Local app|
|Library|Count (Checkpoint unit) - quiz.tsx:38|Input set panna|Select|Pages/Chapters/Ended sessions|Form-la Pages/Chapters/Ended sessions|quiz|Form / local|
|Library|Every (Checkpoint interval) - quiz.tsx:39|Input set panna|Select|1–32|Form-la 1–32|quiz|Form / local|
|Library|Format (Quiz format) - quiz.tsx:40|Input set panna|Select|Adaptive/Multiple choice/Short answer/Descriptive|Form-la Adaptive/Multiple choice/Short answer/Descriptive|quiz|Form / local|
|Library|Return to regular quiz · quiz.tsx:41|Quiz / normal quiz|Click|Quiz ready|normal quiz|UI|Browser|
|Library|answer option · quiz.tsx:44|Quiz / option select|Click|Quiz ready|option select|UI|Browser|
|Library|Quiz answer · quiz.tsx:45|Input set panna|Enter|response type|Form-la response type|quiz|Form / local|
|Library|Optional oral answer · quiz.tsx:46|Quiz / voice form|Expand|—|voice form|UI|Browser|
|Library|Oral response · quiz.tsx:48|Input set panna|Choose file|15s mono WAV|Form-la 15s mono WAV|voice/listen|Sarvam gate|
|Library|Submit answer · quiz.tsx:55|Quiz / answer feedback|Click|Reviewed response|answer feedback|quiz/answer|Local app|
|Library|Skip question · quiz.tsx:55|Quiz / unscored skip|Click|Current question|unscored skip|quiz/answer|Local app|
|Library|Understanding and gaps · quiz.tsx:72|Learning / concept status|Expand|—|concept status|learning|Local app|
|Library|Reassess [term] - quiz.tsx:83|Learning / same term retry|Click|Missed term|same term retry|learning|Local app|
|Library|Suggest next action / Retry next action - quiz.tsx:101|NextAction / next suggestion|Click|Active journey|next suggestion|workflow|Local app|
|Library|Dismiss request · quiz.tsx:102|NextAction / pending clear|Click|NextAction ready|pending clear|UI|Browser|
|Library|Update knowledge graph · quiz.tsx:102|NextAction / graph rebuild|Click|NextAction ready|graph rebuild|workflow|Local app|
|Library|Recall practice · quiz.tsx:115|Memory / review panel|Expand|—|review panel|memory|Local app|
|Library|Review minutes · quiz.tsx:117|Input set panna|Enter|0–120 minutes|Form-la 0–120 minutes|memory|Form / local|
|Library|Plan review · quiz.tsx:118|Memory / due queue|Click|Available minutes|due queue|memory|Local app|
|Library|Reveal [term] - quiz.tsx:124|Memory / evidence reveal|Expand|—|evidence reveal|UI|Browser|
|Library|Again / Hard / Good / Easy · quiz.tsx:125|Memory / rating save|Click|Revealed term|rating save|memory|Local app|
|Library|Undo latest rating · quiz.tsx:126|Memory / last rating undo|Click|Last review|last rating undo|memory|Local app|
|Library|Reading & progress / Close reader - reading.tsx:41|Reading / reader panel|Click|Reading ready|reader panel|reading|Local app|
|Library|Retry saved event · reading.tsx:109|Workspace / same event retry|Click|Pending event|same event retry|events|Local app|
|Library|Discard pending request · reading.tsx:110|Workspace / local pending clear|Click|Workspace ready|local pending clear|UI|Browser|
|Library|Read [filename] - reading.tsx:114|Workspace / file open|Click|PDF or EPUB|file open|files|Local app|
|Library|Previous · reading.tsx:125|Workspace / mun unit|Click|Workspace ready|mun unit|files|Local app|
|Library|Next · reading.tsx:126|Workspace / adutha unit|Click|Workspace ready|adutha unit|files|Local app|
|Library|Go to page · reading.tsx:127|Input set panna|Enter|page number|Form-la page number|files|Form / local|
|Library|Go · reading.tsx:127|Workspace / jump|Click|Valid page|jump|files|Local app|
|Library|Chapter · reading.tsx:127|Input set panna|Select|section choose|Form-la section choose|files|Form / local|
|Library|Zoom out · reading.tsx:128|Workspace / 25% kurai|Click|Workspace ready|25% kurai|UI|Browser|
|Library|Fit width · reading.tsx:129|Workspace / 100% reset|Click|Workspace ready|100% reset|UI|Browser|
|Library|Zoom in · reading.tsx:130|Workspace / 25% kootu|Click|Workspace ready|25% kootu|UI|Browser|
|Library|Previous passage / Next passage - reading.tsx:138|Workspace / passage change|Click|Workspace ready|passage change|files|Local app|
|Library|Include visible interaction time on this unit · seconds s · reading.tsx:140|Input set panna|Tick|time tracking|Form-la time tracking|events|Form / local|
|Library|Confirmed printed page (optional) · reading.tsx:143|Input set panna|Enter|print equivalent|Form-la print equivalent|events|Form / local|
|Library|Confirm page read / Confirm whole section read - reading.tsx:145|Workspace / read claim save|Click|Read unit|read claim save|events|Local app|
|Library|Record physical reading · reading.tsx:163|Workspace / paper form|Expand|—|paper form|UI|Browser|
|Library|First printed page · reading.tsx:168|Input set panna|Enter|first page|Form-la first page|events|Form / local|
|Library|Last printed page (inclusive) · reading.tsx:169|Input set panna|Enter|inclusive end|Form-la inclusive end|events|Form / local|
|Library|Minutes (optional) · reading.tsx:170|Input set panna|Enter|1–720|Form-la 1–720|events|Form / local|
|Library|Reading date · reading.tsx:171|Input set panna|Enter|past/today|Form-la past/today|events|Form / local|
|Library|I read these pages in the selected edition. · reading.tsx:172|Input set panna|Tick|edition check|Form-la edition check|events|Form / local|
|Library|Save physical reading · reading.tsx:173|Workspace / range save|Click|Range, date, tick|range save|events|Local app|
|Library|Review or correct claims · reading.tsx:175|Workspace / claim list|Expand|—|claim list|UI|Browser|
|Library|Withdraw claim · reading.tsx:178|Workspace / claim reverse|Click|Claim + confirmation|claim reverse|events|Local app|
|Library|Preview updated plan · reading.tsx:182|Workspace / revision preview|Click|Workspace ready|revision preview|revision|Local app|
|Library|Confirm updated plan · reading.tsx:184|Workspace / revision save|Click|Verified proposal|revision save|plans/confirm|Local app|
|Library|Refresh notebook · reading.tsx:260|Notebook / notebook reload|Click|Notebook ready|notebook reload|study|Local app|
|Library|Annotation source · reading.tsx:264|Input set panna|Select|digital or print|Form-la digital or print|study|Form / local|
|Library|Start digital session / Start physical session - reading.tsx:266|Notebook / timer start|Click|Notebook ready|timer start|study/session|Local app|
|Library|Pause session · reading.tsx:270|Notebook / timer pause|Click|Active session|timer pause|study/session|Local app|
|Library|Resume session · reading.tsx:270|Notebook / timer continue|Click|Paused session|timer continue|study/session|Local app|
|Library|End session · reading.tsx:271|Notebook / session ended|Click|Notebook ready|session ended|study/session|Local app|
|Library|Cancel session · reading.tsx:271|Notebook / session cancelled|Click|Notebook ready|session cancelled|study/session|Local app|
|Library|Printed page · reading.tsx:275|Input set panna|Enter|page anchor|Form-la page anchor|study/notes|Form / local|
|Library|Chapter reference · reading.tsx:275|Input set panna|Enter|chapter text|Form-la chapter text|study/notes|Form / local|
|Library|User-supplied quotation · reading.tsx:276|Input set panna|Enter|quote type|Form-la quote type|study/notes|Form / local|
|Library|Personal note · reading.tsx:278|Input set panna|Enter|note body|Form-la note body|study/notes|Form / local|
|Library|Concept · reading.tsx:279|Input set panna|Enter|topic tag|Form-la topic tag|study/notes|Form / local|
|Library|Save note / Update note - reading.tsx:280|Notebook / note save|Click|Note and anchor|note save|study/notes|Local app|
|Library|Cancel edit · reading.tsx:281|Notebook / edit close|Click|Notebook ready|edit close|UI|Browser|
|Library|Add bookmark · reading.tsx:281|Notebook / location save|Click|Notebook ready|location save|study/notes|Local app|
|Library|Mark PDF page / Save highlight - reading.tsx:281|Notebook / page or quote save|Click|Page or selection|page or quote save|study/notes|Local app|
|Library|Search notes and concepts · reading.tsx:283|Input set panna|Enter|filter list|Form-la filter list|UI|Browser|
|Library|Open mark · reading.tsx:291|Notebook / anchor jump|Click|Valid document|anchor jump|study/notes|Local app|
|Library|Edit note · reading.tsx:292|Notebook / edit open|Click|Notebook ready|edit open|UI|Browser|
|Library|Export JSON · reading.tsx:293|Notebook / one JSON file|Click|Notebook ready|one JSON file|UI|Browser|
|Library|Delete entry · reading.tsx:294|Notebook / permanent delete|Click|Saved entry + confirmation|permanent delete|study/notes|Local app|
|Library|Ask about this book · reading.tsx:315|Tutor / tutor panel|Expand|—|tutor panel|ask|Local app|
|Library|Evidence · reading.tsx:319|Input set panna|Select|read source select|Form-la read source select|ask|Form / local|
|Library|Book question · reading.tsx:323|Input set panna|Enter|400 chars max|Form-la 400 chars max|ask|Form / local|
|Library|Explanation · reading.tsx:324|Input set panna|Select|Exact evidence/Simple/Study example|Form-la Exact evidence/Simple/Study example|ask|Form / local|
|Library|Reply language · reading.tsx:325|Input set panna|Select|English/Tamil|Form-la English/Tamil|ask|Form / local|
|Library|Ask question / Searching... - reading.tsx:326|Tutor / answer or gap|Click|Question + evidence|answer or gap|ask|Local app|
|Library|Clear answers · reading.tsx:326|Tutor / screen clear|Click|Tutor ready|screen clear|UI|Browser|
|Library|Open citation · reading.tsx:333|Tutor / source jump|Click|Document citation|source jump|ask|Local app|
|Library|Spoken language · reading.tsx:388|Input set panna|Select|English/Tamil/mixed|Form-la English/Tamil/mixed|voice|Form / local|
|Library|Recording · Stop recording · reading.tsx:389|VoicePanel / capture stop|Click|VoicePanel ready|capture stop|UI|Browser|
|Library|Record up to 14 seconds · reading.tsx:389|VoicePanel / mic start|Click|Microphone permission|mic start|UI|Browser|
|Library|Voice clip · reading.tsx:390|Input set panna|Choose file|clip choose|Form-la clip choose|voice|Form / local|
|Library|audio · reading.tsx:391|VoicePanel / preview|Play|VoicePanel ready|preview|UI|Browser|
|Library|Transcribe clip · reading.tsx:392|VoicePanel / draft transcript|Click|Clip + paid approval|draft transcript|voice/listen|Sarvam gate|
|Library|Discard clip · reading.tsx:395|VoicePanel / clip clear|Click|VoicePanel ready|clip clear|UI|Browser|
|Library|Review transcript · reading.tsx:396|Input set panna|Enter|words correct|Form-la words correct|voice/listen|Form / local|
|Library|Use as question · reading.tsx:398|VoicePanel / question fill|Click|Reviewed text|question fill|UI|Browser|
|Library|Suggest translation · reading.tsx:399|VoicePanel / translation draft|Click|Single language + consent|translation draft|voice/translate|Sarvam gate|
|Library|Save voice note · reading.tsx:400|VoicePanel / reviewed note save|Click|Text + confirmation|reviewed note save|study/notes|Local app|
|Library|Confirm pages [range] · reading.tsx:401|VoicePanel / range verify + save|Click|Recognized range + confirmation|range verify + save|events|Local app|
|Library|Use reviewed translation · reading.tsx:406|VoicePanel / translation fill|Click|VoicePanel ready|translation fill|UI|Browser|
|Library|Voice · reading.tsx:421|Input set panna|Select|voice choose|Form-la voice choose|voice/speak|Form / local|
|Library|Prepare speech · reading.tsx:422|SpeechOutput / answer audio|Click|Validated reply + consent|answer audio|voice/speak|Sarvam gate|
|Library|audio · reading.tsx:423|SpeechOutput / play/pause|Play|SpeechOutput ready|play/pause|UI|Browser|
|Library|Play again · reading.tsx:424|SpeechOutput / restart|Click|SpeechOutput ready|restart|UI|Browser|
|Library|Stop playback · reading.tsx:425|SpeechOutput / stop|Click|SpeechOutput ready|stop|UI|Browser|
|Library|Read recap locally · recovery.tsx:23|Recovery / device speech|Click|Recap + system voice|device speech|UI|Browser|
|Library|Stop audio · recovery.tsx:23|Recovery / speech stop|Click|Recovery ready|speech stop|UI|Browser|
|Library|Resume saved position · recovery.tsx:25|Recovery / saved place|Click|Saved position|saved place|recovery|Local app|
|Library|Not now · recovery.tsx:27|Recovery / dismiss|Click|Recovery ready|dismiss|UI|Browser|

Native audio controls browser poruthu maarum. Graph-la node click, pan, zoom, fit view use pannu. Default graph drag panni pudhu relation create panna mudiyadhu. Browser confirm dialog-la Cancel kudutha delete, withdrawal, paid send maadhiri protected action proceed aagaadhu. App header book icon decorative. Settings gear, password reset button, separate admin menu indha routes-la illa.

---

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

---

# Oru click-oda full journey

Browser-la Save book click pannum bodhu UI oru JSON request anuppum. JSON-na field name + value pair. Next.js request-a FastAPI-kku forward pannum. FastAPI session-la owner yaaru-nu check pannum. Python data valid-aa nu paathu SQLAlchemy moolama PostgreSQL-la save pannum. Thirumba book ID response varum. React list update pannum.

```mermaid
flowchart LR
 U["Reader / Edge"] --> N["Next.js + React :3000"]
 N -->|"/api/v1/* rewrite"| F["FastAPI :8000"]
 F --> A["Session + input checks"]
 A --> B["Python business rules"]
 B --> S["SQLAlchemy / psycopg"]
 S --> P[("PostgreSQL :55432")]
 P <--> W["Ingestion worker"]
 W --> X["PyMuPDF, EPUB, RapidOCR"]
 B --> R["Local MiniLM + BM25"]
 B --> M["FSRS, NetworkX, heuristics"]
 B -->|optional search| O["Open Library"]
 B --> G["Consent and budget checks"]
 G -. approved only .-> V["Sarvam services"]
```

## Stack eppadi connect aagudhu?

|Technology and version|Edhukku, enga?|
|---|---|
|Node 24.15.0, npm 11.12.1|Verified build host. npm lock use panni frontend dependencies install pannum. Node Next server run pannum|
|Next.js 16.5.3, React and React DOM 19.3.1|App Router page files URL define pannum. React state busy, error, selected edition manage pannum. next.config.mjs API rewrite browser same origin maintain pannum|
|TypeScript 5.9.3, Tailwind 4.3.5|Field type mistakes build time-la catch. Utility styles responsive card layout-ku|
|@xyflow/react 13.1.0|Backend graph nodes/edges interactive canvas-la render pannum|
|Python 3.13.3, FastAPI 0.168.5, Uvicorn 0.58.0, Pydantic 2.14.4|HTTP server, route dispatch, typed validation. Invalid request backend-la stop aagum|
|PostgreSQL 18, SQLAlchemy 2.0.59, psycopg 3.3.11, Alembic 1.20.1|Relational records and transactions. Python query → driver → DB. Alembic schema versions track pannum|
|argon2-cffi 25.1.0|security.py Argon2id login secret hash verify pannum. Raw session token-ku SHA-256 digest separate|
|PyMuPDF 2.3, defusedxml 0.7.1|PDF pages and EPUB XML processing. Archive paths, content validation separate|
|RapidOCR 3.10.1, OpenCV headless 5.1.0.95, Pillow 13.0.0|Scanned image preparation, OCR text extraction. Dependency risk chapter 15|
|paraphrase-multilingual-MiniLM-L12-v2, tokenizers 0.22.2, ONNX Runtime 1.32.0, NumPy 2.5.5|Local CPU inference, vector similarity. tests/setup_minilm.py revision and SHA verify pannum|
|FSRS 6.3.5, NetworkX 3.7|Review time estimate, graph dependency traversal. Equivalent deterministic operations-ku chat call thevai illa|
|HTTPX 0.29.0|External service adapter HTTP request and timeout|
|pytest 9.2.0, Playwright Core 1.66.1, ESLint 10.17.0, Ruff 0.17.8|Backend assertions, Edge journeys, TypeScript/JS and Python quality checks|

## Database map

Primary key-na oru row-oda unique ID. Foreign key-na linked table row reference. Oru owner-kku pala books, oru book-kku pala documents. Book ID mattum therinja access kidaikkaadhu. Owner match venum.

|Tables|Relationship and purpose|
|---|---|
|users → auth_sessions|Account and session lifecycle. Logout session revoke pannum|
|users → library_books → documents|Owner, edition, original source and extraction state|
|book_insights|Saved book policy, motivation context|
|plan_versions → plan_books|Previous version link, books covered in schedule|
|reading_positions, reading_events|Current place versus immutable-style claims and reversals|
|study_sessions, annotations|Time state history and anchored notes, marks|
|quiz_attempts, review_events|Quiz evidence and separate recall ratings|
|knowledge_maps, teachbacks|Saved concept graph and application feedback|
|workflow_audit|Reader action replay and outcome|
|insight_usage, parse_usage|Provider reservations and reconciliation. Billing account truth separate|

[Exact schema](../FINAL_SCHEMA.md) · [Architecture](../FINAL_ARCHITECTURE.md) · [Dependencies](../../backend/requirements.txt) · [Browser packages](../../frontend/package.json).

## Security flow

Untrusted browser body-la owner value vandhaalum identity session moolama dhaan. Credentials submit-la same-origin cookie transport, X-Biblion-Request header, server boundary checks irukku. Protected operation-ku session expiry, owner scope, input size and revision verify pannum. Upload process-kku separate worker. File queue accept aana 202-na processing complete-nu artham illa. Wrong edition illa outdated stamp-na fresh state reload pannu.

## Small example — read-only reasoning

```json
{"title":"River","edition":"A","pages":7}
```

Idhu POST /api/v1/library/books/manual body example. Itha run pannala. catalog/api.py manual → catalog/library.py manual_entry. Response ID kidaicha apram dhaan /reading/{book} path usable. {book} place-la actual ID varum.

## Endpoint index

GET-na server-la irundhu data fetch. POST-na input submit. Dashboard POST snapshot read pannum. Ella POST-um write illa. Paths source [OpenAPI snapshot](../FINAL_OPENAPI.json). Handler name chapter 06-la search pannu.

|Method|Path|Handler / action|
|---|---|---|
|GET|/health|Health|
|GET|/api/v1/health/ready|Ready|
|POST|/api/v1/auth/register|Register|
|POST|/api/v1/auth/login|Login|
|GET|/api/v1/auth/me|Me|
|POST|/api/v1/auth/logout|Logout|
|POST|/api/v1/reading/{book}/workflow|Workflow|
|GET|/api/v1/reading/{book}/workflow/health|Health|
|POST|/api/v1/dashboard|Dashboard|
|POST|/api/v1/reading/{book}/practice|Practice|
|POST|/api/v1/reading/{book}/practice/answer|Answer|
|GET|/api/v1/reading/{book}/recovery|Recovery|
|POST|/api/v1/reading/{book}/graph|Graph|
|POST|/api/v1/reading/{book}/memory|Memory|
|POST|/api/v1/reading/{book}/memory/rate|Rate|
|POST|/api/v1/reading/{book}/learning|Learning|
|POST|/api/v1/reading/{book}/quiz|Preview|
|POST|/api/v1/reading/{book}/quiz/answer|Submit|
|POST|/api/v1/books/search|Search|
|GET|/api/v1/library/books|Books|
|POST|/api/v1/library/books|Select Book|
|POST|/api/v1/library/books/manual|Manual|
|GET|/api/v1/library/books/page/{page}|More|
|GET|/api/v1/library/books/{key}|Book|
|POST|/api/v1/library/books/{book}/documents|Upload|
|GET|/api/v1/library/books/{book}/documents|Listing|
|GET|/api/v1/documents/{doc}|Detail|
|POST|/api/v1/documents/{doc}|Change|
|GET|/api/v1/documents/{doc}/original|Original|
|POST|/api/v1/insights/start|Start|
|GET|/api/v1/library/books/{book}/insights|Read|
|POST|/api/v1/library/books/{book}/insights|Generate|
|GET|/api/v1/plans|History|
|GET|/api/v1/plans/older/{before}|Older|
|GET|/api/v1/plans/{version}|Detail|
|POST|/api/v1/plans/preview|Preview|
|POST|/api/v1/plans/confirm|Confirm|
|GET|/api/v1/plans/sources/{book}|Sources|
|GET|/api/v1/reading/{book}|Summary|
|GET|/api/v1/reading/{book}/files/{doc}|Open File|
|GET|/api/v1/reading/{book}/files/{doc}/{unit}|Content|
|POST|/api/v1/reading/{book}/files/{doc}/position|Move|
|POST|/api/v1/reading/{book}/events|Record|
|POST|/api/v1/reading/{book}/revision|Revise|
|POST|/api/v1/reading/{book}/study/session|Session|
|POST|/api/v1/reading/{book}/study/notes|Save|
|POST|/api/v1/reading/{book}/study/notes/{key}/delete/{revision}|Remove|
|GET|/api/v1/reading/{book}/study|Notebook|
|POST|/api/v1/reading/{book}/ask|Ask|
|POST|/api/v1/reading/{book}/voice/listen|Listen|
|POST|/api/v1/reading/{book}/voice/translate|Translate|
|POST|/api/v1/reading/{book}/voice/speak|Playback|

---

# AI, maths, rules — edhu enga use aagudhu?

Model-na data-la train panna pattern matcher. Rule-na code-la explicit condition. Oru kelvikku correct answer kandupidikkavum un access check pannavum same technology thevai illa. Keela code paths backend/ relative. Ovoru step-layum example result-a source-oda verify pannu.

## 1. Catalogue · catalog/domain.py isbn_pair, rank

ISBN-na edition number. ISBN-10/13 checksum validate pannum. normalized text-la case/spacing differences reduce pannum. Search candidates-la exact ISBN, exact title, author match, SequenceMatcher title similarity, language maadhiri criteria order-la rank aagum. Same title River irundhaalum publisher/pages compare pannu. Conflict-na warning and alternate values preserve aagum. Top 12 candidates varaikkum. Idhu metadata search, full book download illa.

## 2. Motivation and genre · insights/core.py resolve, classify, build

Goal, book fields, sources → explicit genre labels and topics check → conflicting evidence irundha cautious suggestion → reader override → goal-based prompt. Water nu title mattum irundha Science proof illa. Science select pannina andha policy use aagum. Label match rules easy-aa audit pannalaam. 5/5 explicit labels evaluation unseen novels classify pannura accuracy illa.

## 3. File processing · ingestion/api.py, worker.py, extract.py, epub.py, quality.py

Upload → ownership, permission, size and structure check → queued job → worker → extraction evidence → review / confirm / complete. PyMuPDF PDF text and render handle pannum. EPUB archive-la allowed content order follow pannum. Photo/scanned page-ku RapidOCR, image processing use pannum. OCR-na image letters-a text-a maathradhu. Block order, method, version retain pannum. 8-kku kammi alphanumeric chars, unreliable characters, OCR block score 0.83-kku keezha illa missing-na issues. 0.83 overall accuracy illa. Photo ingest pannalaam, PDF reader maadhiri photo reader expect pannaadhe. Tutor corpus native PDF/EPUB evidence mattum edukkura branch irukku. Corrected OCR ellam automatic Q&A eligible illa.

## 4. Planning · planner/domain.py estimate → engine.py plan → validator.py

1. Remaining units = total − already covered offset. Start/deadline and allowed days derive pannum.
2. Explicit pace first. Illana sample units × 60 // sample minutes. Adhuvum illana genre default. EPUB-ku sections/hour reader estimate venum.
3. Unit seconds = ceil(3600 / pace). 12 pages/hr → 300 s. 7 pages → 35 min before support. Science defaults 18 units/hr, assessment 20 s, revision 30 s per unit when enabled. Explicit 12/hr + Science support-na 7 × 350 = 2450 s.
4. Shared daily capacity, holidays, priority, start/deadline constraints vachu allocate. Small cases-ku bounded search, infeasibility checks, alternatives. Validated proposal signature, expiry check apram confirm. Exact optimum always guarantee illa.

## 5. Reading evidence · reading/domain.py effective, coverage, aggregate, pace

Withdrawal event old claim-a exclude pannum. Overlapping ranges sort panni merge pannum. 1–3 + 3–5 = 5 pages. 7 total-na floor(10000 × 5 / 7) / 100 = 71.42%. Unknown total-na percent null. PDF page 1 printed page 9-aa irukkalaam. Confirmed mapping irundha mattum physical union-la include pannum. Session timing and claims separate. Pace sample-ku at least 60 s, rate 1–240 units/hour range-la irukkanum. 3 pages 600 s → 18/hour.

## 6. Notebook · study.py intervals, anchor, similar

Session state change timestamps-la active duration sum pannu. Paused time study active time illa. Annotation-ku book, location, source version, quote attach pannum. Edition change aana old reference safe-aa historical aagalam. UI substring search body, concept, chapter, quote, kind fields-la lowercase match. Concept matching limited synonyms. Full semantic search guarantee illa.

## 7. Tutor · tutor.py corpus → retrieval.py rank → tutor.py retrieve, ask

1. Owner, book, edition, document stamp check. Stamp-na source version fingerprint. Saved position varai confirmed units mattum. EPUB current section-la saved block thaandaadhu. Valid specific notebook entry vera source path.
2. Text pieces default width 96, overlap 12. build cap 96 candidates. Question + text MiniLM tokenizer → local ONNX CPU model → padding mask vachu mean → length normalize. Dot product meaning similarity compare pannum.
3. BM25 rare matching terms-ku weight adhigam. n passages-la df passages-la term irundha weight = ln(1 + (n − df + 0.5)/(df + 0.5)). Term count f, passage length L, average A-na contribution = weight × 2.2f / (f + 1.2 × (0.25 + 0.75L/A)).
4. Rank fusion-la positive score list ovvonnukkum zero-based position i use panni 1/(61+i) add pannum. Rendu list-layum first-na 2/61. Lexical and semantic scores direct-aa add panna scale mismatch varum.
5. Normal query dense < 0.51-na skip. Dense < 0.58 and lexical match illa-na skip. Selected entry explain command special case. Sentence support check apram maximum 3 hits. Threshold probability illa.
6. Where does water flow? → page 1 “Water flows east.” Open citation-la original compare pannu. Local answer source sentence and explanation frame. Optional model pick-na ID + exact sentence + safety check. Uncertain / inadequate source-na abstain. Retrieval + evidence-conditioned response dhaan inga RAG pattern. Free-form chat mandatory illa.

## 8. Spoiler control · tutor.py story, corpus

Fiction, Fantasy, Science fiction policy strict. Saved unit 5, confirmed {1,2,5} na first gap 3. Unit 5 matching line irundhaalum strict source set {1,2} mattum. Learning timeline revealed order-la varum. Wrong genre choose pannina expected boundary maaralaam. User supplied note-la already spoiler irundha adha system unsee panna mudiyadhu.

## 9. Checkpoint · quiz.py facts, count, candidate, validate, score

Reliable sentences-la 12–350 characters and at least 3 words filters. Up to 200 candidate facts. Eligible distinct pages/chapters illa matched ended sessions count. Interval gate and old attempts check. Answer word mask panni options / short / descriptive prompt generate pannum. English letters 3+ length words eduthu stop words and duplicates remove pannum. At least 2 terms venum. Length descending sort pannitu first term concept. Supported case last eligible term, otherwise second eligible term. Water flows east example-la Water and flows equal length. Original order preserve aagum. Standard key flows, supported key east. Prompt paarthu answer choose pannu. Reconstruct and validate. Every 5-na 5 eligible units venum. Quiz thirumba thirumba same interval-ku generate aagaadhu.

```python
# Simplified. scores-la True/False mattum
level = "standard"
if scores and not scores[-1]:
    level = "supported"
elif scores[-2:] == [True, True]:
    level = "challenge"
```

Adaptive mapping supported → multiple choice, standard → short, challenge → descriptive. Manual format override irukku. Short/choice strip + casefold exact match. EAST and east match. Synonym guarantee illa. Describe needs review, skip no inference. Oral answer submit mun transcript confirm.

## 10. Comprehension · learning.py summary

Attempts ellam count. Scored booleans mattum accuracy-ku. Latest max 3 scores average. True, False, True → 2/3. Last two wrong-na repeated errors. Illana last three mixed-na inconsistent. Aduthadhu two correct-na previously demonstrated. Latest wrong-na possible gap. No history unassessed, evidence pathala-na insufficient. 3-kku kammi scored-na high uncertainty. Page count-la irundhu understanding infer pannaadhu.

## 11. Memory Digital Twin · memory.py replay, project, budget, queue

Review events → Again 1, Hard 2, Good 3, Easy 4 → FSRS scheduler fuzzing off → next due, retrievability estimate. Undo-na effective reviews replay pannum. FSRS library interval compute pannum. Fixed percentage daily subtract pannaadhu. Priority = 2 × misses + failures + (last irundha 1). Due illa already due cards sort by descending priority, due time, term. Today's plan capacity irundha remaining free minutes-ku cap. Maximum cards = minutes // 2. 5 min → 2 cards. Estimate un memory scan illa.

## 12. Graph · graph.py match, link, extend

Concept / character node ID-ku owner, book, stamp, kind, normalized term fingerprint. Explicit relationship evidence vachu directed edge. A requires B irundha B requires A add panna cycle varumaa-nu NetworkX path check. Different books same kind and term-na shared term. Definition conflict-na compare definitions. Alias-na possible synonym. Automatic merge illa. Extraction miss aagalaam.

## 13. Recovery · recovery.py eligibility

Gap = max(0, today − last claim day). History illa-na unknown. Tracked source-la remaining zero-na completed. Active + gap ≥ 7 days-na recap offer. Paused book-ku auto-resume illa. Correct saved version irundha resume. Browser speech voice optional.

## 14. Application · practice.py assess

Missing word recall exact match. Explanation words lowercase set. Unsure/maybe/unknown illa four unique words-kku kammi-na uncertain. Illana term + action word + reason connector irundha supported structure. Term mattum irundha partial. Term illa-na unlinked. “I would test water because it flows east” term water-na structure satisfy pannum. Scientific correctness proof illa. Programming answer execute aagaadhu.

## 15. Orchestration · gateway.py dispatch, workflow

Permission and replay ID → inactive state denial → explicit graph action separate → recommendation-ku return gap first, review queue next unless ready quiz proposal, quiz ready next, otherwise continue reading. Suggestion automatic progress write illa. Workflow audit, bounded requests and health checks irukku. Security and provider gates chapters 08, 12-la irukku.

[Evaluation protocol](../FINAL_PROTOCOL.md) · [Results](../FINAL_AI_EVALUATION.md). 45/50 retrieval, 45/45 returned provenance, 20/20 negative abstentions. 40/40 generated options correct reconstruction. Tamil quiz 0/10. Prepared corpus results dhaan.

---

# Sarvam AI — paid request eppo pogum?

API key file-la irukkaradhu mattum live permission illa. App process settings read pannum. .env automatic-aa read pannaadhu. Provider disabled-na local paths use pannu. Indha guide exercise-ku **0 paid requests, 0 credits**. Munnadi irundha two-call approval mudinjiduchu.

|Feature and source|Trigger and outgoing data|Model / endpoint|Response check|Fallback / evidence|
|---|---|---|---|---|
|Genre · insights/api.py, insights/provider.py|Review external option, explicit consent + gates. Allowed genre labels and source codes|sarvam-105b · /v2/chat/completions|Strict JSON Choice. Allowed genre and source, compare/explain prompt only|Generate motivation local. Full live integration prove pannala|
|Tutor · tutor.py external_pick|Backend external + consent. Question and limited evidence text/source IDs. Regular Ask question UI external flag set pannaadhu|sarvam-105b · /v1/chat/completions in code|Pick schema, exact source sentence, unsafe check. uncertain-na accept pannaadhu|Local extractive path. Runtime v1 compatibility live verify pannala|
|Voice and quiz · speech.py transcribe, voice.py listen|Transcribe clip illa Oral response WAV upload confirm pannina mono clip + spoken language/mode|saaras:v4 · /speech-to-text|WAV format bounds, transcript review, quiz submit confirmation|Type answer. Stage 10 synthetic live samples, Stage 20 replay|
|Translation · voice.py translate|Suggest translation, permission, edited transcript + language pair. Mixed mode-la button disabled|sarvam-translate:v1 · /translate|translated_text suggestion review → Use reviewed translation|Manual question. Historical one live example|
|Spoken reply · voice.py playback, speech.py speak|Prepare speech consent. Rechecked cited answer, language and voice|bulbul:v4-flash · /text-to-speech|Citation validate, audio decode, browser playback|Read text. Historical three live calls. Recovery device speech separate|
|One-page external OCR · ingestion/akshar.py|Eligible page-la Consider external OCR → Authorize one page + confirm. Single rendered page only|Document AI Parse · /doc-ai/v1/job/ base, submit/status/output|Completed one-page nonpartial payload, extraction checks|Local RapidOCR / manual review. Mock only|

## Privacy and cost

1. Permission illa-na send pannaadhe. Book rights and external disclosure rendu separate decisions. Open Library search Sarvam illa. Adhukkum search terms veliya pogum.
2. insights/provider.py config, blocked, reserve-la enabled, disclosure, spend, verified conversion, model, timeout, retries, maximum cost and remaining budget check. Bound-na request-ku maximum reserve. 450-credit reserve-ku keezha authorization illa. Exact live balance app guess pannaadhu.
3. insight_usage and parse_usage-la reservation and confirmed cost account pannum. Timeout-na charge aagala-nu assume panna koodaadhu. OCR unresolved-na auto resubmit illa. HTTP failure, invalid payload, insufficient funds-na text/local route choose pannu.
4. STT-na audio → transcript. TTS-na text → audio. Local quiz file select pannumbodhu paid confirmation varalaam. Practice audio file browser playback and typed transcript. Indha rendu different.
5. Stage 10-la 3 STT, 3 TTS, 1 translation. Tamil synthetic sample-la 3 reference words-ku 3 edits. Mixed-la 3-ku 2. Meaning thappa maaralaam. Stage 20-la separate original sentence probes rendu, valid grounded answer and unsupported null. 141 input + 26 output tokens. Historical pretax estimate INR 0.00206, billed credits theriyala. Live calls ippo repeat pannala.

[Recorded API evidence](../FINAL_SARVAM_VERIFICATION.md) · [Cost reconciliation](../FINAL_API_EXPENDITURE.md). Provider URL versions repository snapshot. Current provider support independently retest pannala.

---

# Python code eppadi padikkanum?

Button click pannina udane ella functions-um odadhu. Mudhala request route, aduthu permission, apram business rule, kadaisila response. Indha index-la caller-na endha function indha name-a call pannudhu-nu static clue. Same name vera file-layum irukkalaam. Decorator HTTP method irundha adhu direct route. Input column-la self-na current object, db-na database connection, q-na validated request. Logic column-la source-la theriyura call names, guard illa calculation irukkum. Return-la truncated expression irundha source line-la full expression paaru. None return aanaalum DB write nadakkalaam.

## Moonu code journeys

1. Login-la routes.login credentials vaangum. identity.login account find panni password hash verify pannum. Browser-ku session cookie, server-la token digest. Adutha request-la routes.current principal check pannum. Vera owner book ID kudutha owner query fail aagum.
2. Answer-ku tutor.ask -> corpus -> retrieve -> retrieval.rank. Read scope-ku veliya irukkura passages first-e remove aagum. Answer text-ai source sentence-oda compare pannalaam. Details chapter 07.
3. Daily plan-ku planner/api.preview draft-a calculate pannum. Allocation candidate-a validator check pannum. confirm signature, expiry, revision check pannina apram thaan version save. Preview mattum pannina plan active aagaadhu.

## Function index

### backend/alembic/versions/0001_identity.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0001_identity.py|schema structure define/change pannum|migration run|target, role|op.create_table -> sa.Column -> sa.String -> sa.DateTime -> sa.func.now|side effect / None|schema version|
|downgrade L67|0001_identity.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0002_library.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L11|0002_library.py|schema structure define/change pannum|migration run|target, role|op.create_table -> sa.Column -> sa.ForeignKey -> sa.String -> sa.DateTime|side effect / None|schema version|
|downgrade L53|0002_library.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0003_documents.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L12|0003_documents.py|schema structure define/change pannum|migration run|target, role|op.create_unique_constraint -> op.get_bind -> sa.MetaData -> sa.Table -> sa.Column|side effect / None|schema version|
|downgrade L32|0003_documents.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table -> op.drop_constraint|side effect / None|schema version|

### backend/alembic/versions/0004_insights.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0004_insights.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> op.get_bind -> tables|side effect / None|schema version|
|downgrade L27|0004_insights.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0005_planner.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0005_planner.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> op.get_bind -> bind.dialect.identifier_preparer....|side effect / None|schema version|
|downgrade L23|0005_planner.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0006_reading.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0006_reading.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> op.get_bind -> tables|side effect / None|schema version|
|downgrade L24|0006_reading.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0007_study.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0007_study.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> tables -> t.create|side effect / None|schema version|
|downgrade L26|0007_study.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0008_quiz.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0008_quiz.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L19|0008_quiz.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0009_memory.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0009_memory.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L19|0009_memory.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0010_graph.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0010_graph.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L21|0010_graph.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0011_practice.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0011_practice.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L19|0011_practice.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/alembic/versions/0012_gateway.py -> schema version

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|upgrade L10|0012_gateway.py|schema structure define/change pannum|migration run|target, role|sa.MetaData -> sa.Table -> sa.Column -> table(meta).create -> op.get_bind|side effect / None|schema version|
|downgrade L18|0012_gateway.py|schema structure define/change pannum|migration run|target, role|guard target != 'migration_test' -> RuntimeError -> op.drop_table|side effect / None|schema version|

### backend/catalog/api.py -> edition lookup

Classes / data types -> Choice

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|catalog L27|api.py|edition lookup -> catalog|edition lookup flow|request|direct result|request.app.state.catalog|edition lookup|
|search L35|api.py|edition lookup -> search|router.post('/books/search')|query, principal, engine|engine.search|Results|edition lookup|
|select_book L40|api.py|edition lookup -> select book|router.post('/library/books', status_code=201)|choice, principal, db, engine|library.add -> engine.resolve|View|edition lookup|
|manual L46|api.py|edition lookup -> manual|router.post('/library/books/manual', status_code=201)|data, principal, db|library.add -> library.manual_entry|View|edition lookup|
|books L51|api.py|edition lookup -> books|router.get('/library/books')|principal, db|library.listing|list[View]|edition lookup|
|more L56|api.py|edition lookup -> more|router.get('/library/books/page/{page}')|page, principal, db|Path -> library.listing|list[View]|edition lookup|
|book L63|api.py|edition lookup -> book|router.get('/library/books/{key}')|key, principal, db|library.get|View|edition lookup|

### backend/catalog/domain.py -> edition lookup

Classes / data types -> Input, Query, Manual, Edition, View

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|normalized L40|domain.py|consistent format-ku maathum|rank, score|value|' '.join -> unicodedata.normalize('NFKC', val? -> unicodedata.normalize|' '.join(unicodedata.normalize('NFKC', value or '').casefold().split())|edition lookup|
|isbn_pair L44|domain.py|edition lookup -> isbn pair|clean, view|value|guard not isinstance(value, str) or len(value) > 32 or (not r? -> isinstance -> len -> re.fullmatch -> ValueError -> value.replace(' ', '').replace('-...|str(-sum((int(c) * (1 + 2 * (i % 2)) for i, c in enumerate(body))) % 10) / (body + ('X' if check == ...|edition lookup|
|isbn_pair.check13 L53|domain.py|edition lookup -> check13|isbn_pair|body|str -> sum -> int -> enumerate|str(-sum((int(c) * (1 + 2 * (i % 2)) for i, c in enumerate(body))) % 10)|edition lookup|
|Input.clean L76|domain.py|consistent format-ku maathum|edition lookup flow|cls, v|isbn_pair|isbn_pair(v)[1] if v is not None else None|edition lookup|
|Query.check L88|domain.py|input correct-aa irukka check pannum|edition lookup flow|self|guard self.isbn and self.page != 1 -> ValueError -> sum -> map|self|edition lookup|
|Manual.valid_date L109|domain.py|edition lookup -> valid date|edition lookup flow|cls, v|guard v is not None -> re.fullmatch -> ValueError -> date.fromisoformat -> v.count|v|edition lookup|
|Edition.source L131|domain.py|edition lookup -> source|edition lookup flow|self|guard self.origin == 'manual' -> ValueError -> re.fullmatch|self|edition lookup|
|view L153|domain.py|edition lookup -> view|edition lookup flow|item, uid|guard item.origin == 'openlibrary' -> View -> item.model_dump -> isbn_pair -> item.published.count|View(**item.model_dump(), id=uid, source_url=url, isbn10=isbn_pair(item.isbn)[0] if item.isbn else N...|edition lookup|
|rank L173|domain.py|match quality evaluate pannum|edition lookup flow|query, items|guard other == item or not (item.isbn and item.isbn == other.? -> normalized -> int -> bool -> any -> SequenceMatcher(None, title, valu...|(int(bool(query.isbn and query.isbn == item.isbn)), int(bool(title and title == value)), int(bool(au...|edition lookup|
|rank.score L174|domain.py|match quality evaluate pannum|edition lookup flow|item|normalized -> int -> bool -> any -> SequenceMatcher(None, title, valu...|(int(bool(query.isbn and query.isbn == item.isbn)), int(bool(title and title == value)), int(bool(au...|edition lookup|

### backend/catalog/library.py -> edition lookup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|manual_entry L12|library.py|edition lookup -> manual entry|edition lookup flow|data|Edition -> data.model_dump -> datetime.now|Edition(**data.model_dump(), origin='manual', retrieved=datetime.now(UTC))|edition lookup|
|saved L16|library.py|edition lookup -> saved|add, get, listing|row|Edition -> view|view(item, row.id)|edition lookup|
|add L28|library.py|validated result save pannum|edition lookup flow|db, owner, item|guard row is None -> db.scalar -> insert(LibraryBook).values(owner_? -> insert(LibraryBook).values -> insert -> item.model_dump|saved(row)|edition lookup|
|own L49|library.py|identity illa access scope check pannum|get, listing|owner|select(LibraryBook).where -> select|select(LibraryBook).where(LibraryBook.owner_id == owner)|edition lookup|
|get L53|library.py|related data edukkum|edition lookup flow|db, owner, key|guard row is None -> db.scalar -> own(owner).where -> own -> Rejection -> saved|saved(row)|edition lookup|
|listing L60|library.py|related data edukkum|edition lookup flow|db, owner, page|db.scalars -> own(owner).order_by(LibraryBook.c? -> own(owner).order_by -> own -> LibraryBook.created_at.desc|[saved(r) for r in rows]|edition lookup|

### backend/catalog/providers.py -> edition lookup

Classes / data types -> Failure, Provider, OpenLibrary, GoogleBooks

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Failure.__init__ L32|providers.py|edition lookup -> init|edition lookup flow|self, reason, delay|direct result|side effect / None|edition lookup|
|Provider.search L40|providers.py|edition lookup -> search|edition lookup flow|self, query|direct result|list[Edition]|edition lookup|
|retry_after L43|providers.py|edition lookup -> retry after|fetch|value|max -> int -> (parsedate_to_datetime(value) - d? -> parsedate_to_datetime -> datetime.now|max(1, int(value)) / 60|edition lookup|
|fetch L55|providers.py|edition lookup -> fetch|search, search|url, params, headers, transport|guard url not in (GOOGLE, OL + '/api/books', OL + '/search.js? -> re.fullmatch -> Failure -> monotonic -> logging.getLogger(name).setLevel -> logging.getLogger|obj|edition lookup|
|values L117|providers.py|edition lookup -> values|strings, ol_edition|raw|isinstance|raw if isinstance(raw, list) else [] if raw is None else [raw]|edition lookup|
|strings L121|providers.py|edition lookup -> strings|first, ol_edition, parse_open|raw|guard isinstance(v, dict) -> values -> isinstance -> v.get -> v.strip -> v.isprintable|tuple(dict.fromkeys(output))[:12]|edition lookup|
|first L131|providers.py|edition lookup -> first|observation, ol_edition, search|raw|next -> iter -> strings|next(iter(strings(raw)), None)|edition lookup|
|number L135|providers.py|edition lookup -> number|ol_edition, search|value, maximum|type|value if type(value) is int and 0 &lt; value &lt;= maximum else None|edition lookup|
|observation L139|providers.py|edition lookup -> observation|ol_edition, search|origin, record, title, ids, published, language|guard len(valid) > 1 -> set -> valid.add -> isbn_pair -> issues.append -> len|Edition(origin=origin, record=record, title=title, retrieved=datetime.now(UTC), isbn=next(iter(valid...|edition lookup|
|ol_edition L179|providers.py|edition lookup -> ol edition|parse_open|raw, work, authors|guard not key -> raw.get -> first -> raw.get('identifiers', {}).get -> re.fullmatch -> str|observation('openlibrary', key.removeprefix('/books/'), raw.get('title'), ids, raw.get('publish_date...|edition lookup|
|parse_open L215|providers.py|edition lookup -> parse open|search|obj, q|guard q.isbn -> obj.get -> isinstance -> Failure -> str(doc.get('key', '')).removepre? -> str|[] / out|edition lookup|
|OpenLibrary.__init__ L256|providers.py|edition lookup -> init|edition lookup flow|self, contact, transport|guard contact and re.fullmatch('[\\w.+-]+@[\\w.-]+', contact,? -> re.fullmatch|side effect / None|edition lookup|
|OpenLibrary.search L262|providers.py|edition lookup -> search|edition lookup flow|self, q|guard q.isbn -> fetch -> parse_open|parse_open(obj, q)|edition lookup|
|GoogleBooks.__init__ L289|providers.py|edition lookup -> init|edition lookup flow|self, key, transport|direct result|side effect / None|edition lookup|
|GoogleBooks.search L293|providers.py|edition lookup -> search|edition lookup flow|self, q|guard not self.key or q.work -> Failure -> ' '.join -> fetch -> obj.get -> isinstance|[] / out|edition lookup|

### backend/catalog/search.py -> edition lookup

Classes / data types -> Results, Search

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Search.__init__ L23|search.py|edition lookup -> init|edition lookup flow|self, providers, ttl, clock|tuple -> Lock -> OrderedDict -> Counter|side effect / None|edition lookup|
|Search.limit L35|search.py|request limit check pannum|search|self, owner|guard n >= 30 or len(self.buckets) >= 4096 -> self.clock -> self.buckets.items -> self.buckets.get -> len -> Rejection|side effect / None|edition lookup|
|Search.lookup L46|search.py|related data edukkum|search|self, provider, q, owner|guard key in self.cache -> sha256(repr((owner, normalized(q.? -> sha256 -> repr((owner, normalized(q.title),? -> repr -> normalized|(items, True) / (items, False)|edition lookup|
|Search.search L92|search.py|edition lookup -> search|lookup|self, owner, q|guard hit -> self.limit -> self.lookup -> data.extend -> cached.append -> issues.values|Results(items=results, issues=issues, cached=cached)|edition lookup|
|Search.resolve L129|search.py|edition lookup -> resolve|edition lookup flow|self, owner, key|guard record and record[0] == owner and (record[1] > self.clo? -> self.tickets.get -> self.clock -> Rejection|record[2]|edition lookup|

### backend/config.py -> app settings

Classes / data types -> Settings

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Settings.secure L23|config.py|app settings -> secure|app settings flow|self|direct result|self.environment == 'production'|app settings|
|Settings.cookie L27|config.py|app settings -> cookie|app settings flow|self|direct result|'__Host-biblion' if self.secure else 'biblion_local'|app settings|
|Settings.validate_boundary L31|config.py|input correct-aa irukka check pannum|app settings flow|self|guard not self.secure -> ValueError -> urlsplit -> make_url -> self.database.get_secret_value -> url.query.get|self / self|app settings|
|Settings.url L63|config.py|app settings -> url|app settings flow|self|guard self.database -> make_url -> self.database.get_secret_value -> local_url|make_url(self.database.get_secret_value()) / local_url('test' if self.environment == 'test' else 'de...|app settings|
|Settings.load L69|config.py|related data edukkum|app settings flow|cls|cls -> os.getenv|cls(metadata_ttl=os.getenv('METADATA_CACHE_SECONDS', '300'), open_library_contact=os.getenv('OPEN_LI...|app settings|

### backend/contracts.py -> input safety

Classes / data types -> Credentials, Registration, Logout, Account, Status, Error, Rejection

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Credentials.safe_size L22|contracts.py|input correct-aa irukka check pannum|input safety flow|cls, value|guard not raw.strip() or len(raw.encode()) > 1024 -> value.get_secret_value -> raw.strip -> len -> raw.encode -> ValueError|value|input safety|
|Credentials.normalize L30|contracts.py|consistent format-ku maathum|input safety flow|cls, value|guard len(email) > 254 -> value.lower -> len -> ValueError|email|input safety|
|Rejection.__init__ L71|contracts.py|input safety -> init|input safety flow|self, status, code, message|direct result|side effect / None|input safety|

### backend/dashboard.py -> report cards

Classes / data types -> Selection

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|totals L27|dashboard.py|records-la irundhu display data calculate pannum|summary|claims|len -> sum|{'days': len({c['day'] for c in claims}), 'seconds': sum((c['duration'] for c in claims))}|report cards|
|summary L34|dashboard.py|records-la irundhu display data calculate pannum|dashboard|db, user, book, slots, now|guard not s['coverage']['unique'] -> library -> status -> eligibility -> journey -> now.date|(t.c.owner == owner) & (t.c.book == book) / {'id': book, 'title': b.title, 'gapDays': state.pop('day...|report cards|
|summary.scoped L40|dashboard.py|report cards -> scoped|summary, log|t|direct result|(t.c.owner == owner) & (t.c.book == book)|report cards|
|summary.log L58|dashboard.py|report cards -> log|summary|t, fields|r.get -> db.execute -> select(t.c.at, t.c.result).where(? -> t.c.at.desc -> select(t.c.at, t.c.result).where|[{'at': at, **{k: r.get(k) for k in fields}} for at, r in db.execute(select(t.c.at, t.c.result).wher...|report cards|
|dashboard L122|dashboard.py|report cards -> dashboard|router.post('/dashboard')|q, user, db|lock -> latest -> datetime.now -> summary -> dict.fromkeys|dict|report cards|

### backend/database.py -> DB connection

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|pool L6|database.py|DB connection -> pool|DB connection flow|url|create_engine|create_engine(url, pool_size=5, max_overflow=5, pool_timeout=4, pool_pre_ping=True, hide_parameters=...|DB connection|
|transaction L21|database.py|DB connection -> transaction|DB connection flow|request|Session -> db.begin|side effect / None|DB connection|

### backend/gateway.py -> next action

Classes / data types -> Intent

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|dispatch L34|gateway.py|allowed next action choose pannum|workflow|book, q, user, db, stats|guard not items or (q.ref and (not any((i['ref'] == q.ref for? -> Scope -> q.model_dump -> facts -> any -> Rejection|('graph', 'Graph refreshed. Open Personal knowledge graph.') / ('reading', 'Continue reading at your...|next action|
|workflow L72|gateway.py|next action -> workflow|router.post('/workflow')|book, q, user, db, response|guard previous -> monotonic -> lock -> digest -> q.model_dump -> db.execute(select(audit).where(au...|dict|next action|
|health L147|gateway.py|next action -> health|router.get('/workflow/health')|book, user, db|library -> snapshot().items -> snapshot|dict|next action|

### backend/gateway_schema.py -> next action

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|gateway_schema.py|schema structure define/change pannum|next action flow|meta|sa.Table -> c -> sa.ForeignKey -> sa.String -> sa.DateTime|sa.Table('workflow_audit', meta, c('owner', sa.Uuid, sa.ForeignKey('users.id'), primary_key=True), c...|next action|

### backend/graph.py -> concept map

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|norm L35|graph.py|consistent format-ku maathum|match, link, annotations|s|unicodedata.normalize('NFKC', s).? -> unicodedata.normalize|unicodedata.normalize('NFKC', s).strip().casefold()|concept map|
|match L39|graph.py|match quality evaluate pannum|link, extend, add|a, b|guard a['kind'] != b['kind'] or a['book'] == b['book'] -> norm -> ALIASES.get|'compare definitions' / 'possible synonym'|concept map|
|link L55|graph.py|concept map -> link|extend, graph|g, s, t, verb, evidence, fiction|guard s == t or s not in g or t not in g or g.has_edge(s, t, -> ? g.has_edge -> match -> len -> any -> NEEDS.fullmatch|False / True|concept map|
|prereqs L106|graph.py|concept dependencies check pannum|link, graph|g|nx.DiGraph -> d.add_nodes_from -> d.add_edges_from -> g.edges|d|concept map|
|annotations L113|graph.py|concept map -> annotations|extend, add|rows, item, term|guard a['kind'] == 'bookmark' or any((a[k] != item[k] for k i? -> any -> re.search -> norm -> re.escape -> result.append|result[:10]|concept map|
|extend L128|graph.py|concept map -> extend|graph|g, db, owner, book, q, now|guard ident in g or added >= 40 -> library -> facts -> project -> history -> story|digest([owner, book, q.stamp, kind, norm(term)])|concept map|
|extend.key L140|graph.py|concept map -> key|extend, add|term, kind|digest -> norm|digest([owner, book, q.stamp, kind, norm(term)])|concept map|
|extend.add L145|graph.py|validated result save pannum|extend, graph|term, item, kind, card|guard ident in g or added >= 40 -> key -> card.get -> re.match -> re.escape -> g.add_node|side effect / None|concept map|
|graph L203|graph.py|concept map -> graph|router.post('/graph')|book, q, user, db|guard row.book in seen -> lock -> datetime.now -> nx.MultiDiGraph -> extend -> db.execute|result|concept map|

### backend/graph_schema.py -> concept map

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|graph_schema.py|schema structure define/change pannum|concept map flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('knowledge_maps', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_k...|concept map|

### backend/identity.py -> login session

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|register L13|identity.py|account create pannum|login session flow|db, security, data|security.hasher.hash -> data.password.get_secret_value -> db.execute -> insert(User).values(email=data.em? -> insert(User).values|side effect / None|login session|
|login L23|identity.py|identity illa access scope check pannum|login session flow|db, security, data, previous, lifetime|guard not valid or not user or user.status != 'active' -> repository.by_email -> security.verify -> data.password.get_secret_value -> Rejection -> repository.revoke|(user, token)|login session|
|authenticate L44|identity.py|identity illa access scope check pannum|login session flow|db, token|guard not match -> repository.principal -> digest -> re.fullmatch -> Rejection|match|login session|
|logout L55|identity.py|session close pannum|login session flow|db, principal|repository.revoke|side effect / None|login session|

### backend/ingestion/akshar.py -> upload extraction

Classes / data types -> Policy

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Policy.load L32|akshar.py|related data edukkum|submit|cls|os.getenv -> re.fullmatch -> int -> cls -> os.getenv('SARVAM_API_KEY', '').s...|int(raw) if re.fullmatch('[0-9]{1,7}', raw) else 0 / cls(os.getenv('AKSHAR_SPENDING') == 'explicitly...|upload extraction|
|Policy.load.amount L33|akshar.py|upload extraction -> amount|load|k|os.getenv -> re.fullmatch -> int|int(raw) if re.fullmatch('[0-9]{1,7}', raw) else 0|upload extraction|
|Policy.check L52|akshar.py|input correct-aa irukka check pannum|reserve, execute, submit|self|guard not self.approved -> Rejection -> min|min(self.stage, 90, self.group_left, 650, self.development_left, self.balance - 450)|upload extraction|
|reserve L75|akshar.py|call-ku mun cost othukkum|submit|engine, row, index, policy|guard prior -> policy.check -> engine.begin -> conn.execute -> select -> func.pg_advisory_xact_lock|prior / conn.execute(ledger.insert().values(id=uuid4(), owner=row.owner, doc=row.id, location=index,...|upload extraction|
|reconcile L142|akshar.py|usage state update pannum|upload extraction flow|engine, operation, confirmed|engine.begin -> conn.execute -> select -> func.pg_advisory_xact_lock -> conn.execute(select(ledger).where...|side effect / None|upload extraction|
|decode L161|akshar.py|upload extraction -> decode|execute|payload|require -> payload.get -> len -> doc.get -> page.get|observation('parse', 'Sarvam Document AI v1', result, provider_page=1)|upload extraction|
|clean_label L200|akshar.py|upload extraction -> clean label|decode|value|isinstance -> re.fullmatch|value if isinstance(value, str) and re.fullmatch('[a-zA-Z0-9_-]{1,60}', value) else 'unknown'|upload extraction|
|execute L208|akshar.py|upload extraction -> execute|reserve, reconcile, save|engine, op, policy, content, transport, wait|guard policy.check() &lt; op.reserved or op.status not in ('r? -> policy.check -> Rejection -> monotonic -> engine.begin -> conn.execute|json.loads(body) / obs|upload extraction|
|execute.save L219|akshar.py|validated result save pannum|execute|...|engine.begin -> conn.execute -> update(ledger).where(ledger.c.id -> ? update(ledger).where -> update|side effect / None|upload extraction|
|execute.request L223|akshar.py|upload extraction -> request|execute|kind, path|require -> monotonic -> engine.begin -> conn.scalar -> select(ledger.c.calls).where(ledg...|json.loads(body)|upload extraction|
|submit L290|akshar.py|validated result save pannum|upload extraction flow|engine, row, index, consent, policy, transport, wait|guard not consent -> Rejection -> Policy.load -> policy.check -> base64.b64decode -> run|{'state': 'review'}|upload extraction|

### backend/ingestion/api.py -> upload extraction

Classes / data types -> Summary, Preview, Action

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|check_book L51|api.py|input correct-aa irukka check pannum|upload, listing|db, owner, book|guard not db.scalar(select(LibraryBook.id).where(LibraryBook.? -> db.scalar -> select(LibraryBook.id).where -> select -> Rejection|side effect / None|upload extraction|
|owned L60|api.py|identity illa access scope check pannum|detail, original, change|db, owner, doc, lock|guard not row -> select(d).where -> select -> db.execute(q.with_for_update() if? -> db.execute -> q.with_for_update|row|upload extraction|
|summary L68|api.py|records-la irundhu display data calculate pannum|upload, listing, detail|row|Summary.model_validate|Summary.model_validate(row, from_attributes=True)|upload extraction|
|validate L72|api.py|input correct-aa irukka check pannum|upload|name, mime, data|guard not name or len(name) > 120 or re.search('[\\\\/:"*?&lt? -> len -> re.search -> Rejection -> name.rpartition('.')[2].lower -> name.rpartition|(kind, re.sub('[^\\w .()-]', '_', name))|upload extraction|
|upload L92|api.py|upload extraction -> upload|router.post(BOOK, status_code=202)|book, principal, db, file, permission|guard permission != 'local' -> File -> Form -> check_book -> Rejection -> file.file.read|Summary|upload extraction|
|listing L142|api.py|related data edukkum|router.get(BOOK)|book, principal, db|check_book -> summary -> db.execute -> select(*(d.c[k] for k in Summary.? -> select|list[Summary]|upload extraction|
|detail L156|api.py|related data edukkum|router.get(DOC)|doc, principal, db|owned -> report.get -> units.append -> u.get -> Preview|Preview|upload extraction|
|original L189|api.py|upload extraction -> original|router.get(DOC + '/original')|doc, principal, db|owned -> Response|Response(row.original, media_type='application/octet-stream', headers={'Content-Disposition': f'atta...|upload extraction|
|change L210|api.py|upload extraction -> change|router.post(DOC)|doc, data, principal, db, request|guard data.action == 'remove' -> owned -> db.execute -> delete(d).where -> delete -> any|dict|upload extraction|

### backend/ingestion/epub.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|safe L11|epub.py|input correct-aa irukka check pannum|parse, tree|path|require -> len -> path.startswith -> any -> set|path|upload extraction|
|tag L23|epub.py|upload extraction -> tag|parse, visit|node|node.tag.split('}')[-1].lower -> node.tag.split|node.tag.split('}')[-1].lower()|upload extraction|
|parse L27|epub.py|upload extraction -> parse|upload extraction flow|data|guard kind in ('script', 'style', 'iframe', 'object', 'embed'? -> ZipFile -> BytesIO -> archive.infolist -> require -> len|root / ({'title': title, 'manifest': manifest, **metadata}, units)|upload extraction|
|parse.tree L57|epub.py|upload extraction -> tree|parse|path|archive.read -> safe -> require -> len -> xml.fromstring|root|upload extraction|
|parse.visit L99|epub.py|upload extraction -> visit|parse|node, depth, blocks, flags, links|guard kind in ('script', 'style', 'iframe', 'object', 'embed'? -> require -> tag -> flags.add -> node.get -> target.startswith|side effect / None|upload extraction|

### backend/ingestion/extract.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|engine L22|extract.py|upload extraction -> engine|ocr|...|Path -> require -> sha256(path.read_bytes()).hexdige? -> sha256 -> path.read_bytes|rapidocr.RapidOCR(params=params)|upload extraction|
|ocr L59|extract.py|image-la text recognize pannum|photo, pdf_pages|image, steps|guard max(image.size) > 1800 -> image.convert -> max -> image.thumbnail -> steps.append -> ImageStat.Stat|observation('ocr', 'RapidOCR 3.10.1 PP-OCRv6 small CPU', blocks, preprocessing=steps, pixels=image.s...|upload extraction|
|photo L87|extract.py|upload extraction -> photo|process|data, kind, inspect|guard inspect -> Image.open -> BytesIO -> kind.upper -> require -> max|({}, [], 1) / ({}, [unit(0, 'scan:1', [obs], 'photograph')], 1)|upload extraction|
|pdf_pages L107|extract.py|upload extraction -> pdf pages|process, reader_page|data, inspect|guard inspect -> pdf.TOOLS.mupdf_display_errors -> pdf.TOOLS.mupdf_display_warnings -> require -> pdf.open -> doc.metadata.get|(meta, units, len(doc))|upload extraction|
|process L206|extract.py|upload extraction -> process|upload extraction flow|data, kind, inspect|guard kind == 'epub' -> require -> len -> parse -> pdf_pages -> photo|{'title': meta.get('title', ''), 'count': count} / result|upload extraction|
|single_page L229|extract.py|upload extraction -> single page|upload extraction flow|data, kind, index|guard kind == 'pdf' -> pdf.open -> min -> max -> p.get_pixmap -> pdf.Matrix|{'pdf': base64.b64encode(out.getvalue()).decode()}|upload extraction|
|reader_page L252|extract.py|upload extraction -> reader page|upload extraction flow|data, index|pdf_pages -> require -> pdf.open -> min -> max|{'count': count, 'png': base64.b64encode(image.tobytes('png')).decode()}|upload extraction|

### backend/ingestion/quality.py -> upload extraction

Classes / data types -> Invalid

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|require L11|quality.py|upload extraction -> require|clean, observation, validate|condition, message|guard not condition -> Invalid|side effect / None|upload extraction|
|clean L16|quality.py|consistent format-ku maathum|observation|text|require -> isinstance -> len -> text.replace|text.replace('\x00', '�')|upload extraction|
|observation L24|quality.py|upload extraction -> observation|upload extraction flow|method, version, blocks|guard sum((c.isalnum() for c in raw)) &lt; 8 -> require -> len -> enumerate -> clean -> '\n'.join|dict(method=method, engine=version, raw=raw, normalized=normalized, blocks=blocks, issues=issues, in...|upload extraction|
|unit L61|quality.py|upload extraction -> unit|upload extraction flow|index, location, evidence, reason, flags|guard len(evidence) > 1 and evidence[0]['raw'].strip() and (e? -> list -> len -> evidence[0]['raw'].strip -> evidence[0]['normalized'].strip -> chosen['normalized']....|dict(index=index, location=location, evidence=evidence, selected=len(evidence) - 1, reason=reason, m...|upload extraction|
|validate L83|quality.py|input correct-aa irukka check pannum|upload extraction flow|units, count|guard u['location'].startswith(('pdf:', 'scan:')) -> require -> list -> range -> len -> u['location'].startswith|units|upload extraction|

### backend/ingestion/sandbox.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|run L16|sandbox.py|upload extraction -> run|upload extraction flow|data, kind, inspect, page|guard proc.memory_info().rss > 1200 * 1024 ** 2 -> require -> slots.acquire -> os.environ.items -> k.upper -> str|answer|upload extraction|
|run.guard L43|sandbox.py|input correct-aa irukka check pannum|upload extraction flow|...|guard proc.memory_info().rss > 1200 * 1024 ** 2 -> psutil.Process -> child.poll -> proc.memory_info -> child.kill -> child.wait|side effect / None|upload extraction|

### backend/ingestion/schema_v1.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L7|schema_v1.py|schema structure define/change pannum|upload extraction flow|metadata|sa.Table -> col -> sa.String -> sa.DateTime -> sa.func.now|(docs, ledger)|upload extraction|

### backend/ingestion/worker.py -> upload extraction

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|recover L17|worker.py|upload extraction -> recover|work|conn|datetime.now -> timedelta -> conn.execute -> update(d).where(d.c.state == 'run? -> update(d).where|side effect / None|upload extraction|
|work L26|worker.py|upload extraction -> work|upload extraction flow|engine, extract|guard not job -> engine.begin -> recover -> conn.execute(select(d).where(d.c.? -> conn.execute -> select(d).where(d.c.state == 'que...|False / True|upload extraction|

### backend/insights/api.py -> motivation genre

Classes / data types -> Settings, Start

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Settings.safe L33|api.py|input correct-aa irukka check pannum|motivation genre flow|cls, v, info|guard v is not None and (INJECTION.search(v) or any((ord(x) &? -> INJECTION.search -> any -> ord|v|motivation genre|
|start L50|api.py|motivation genre -> start|router.post('/insights/start')|data, user|guard data.kind == 'ISBN' -> isbn_pair -> Rejection -> INJECTION.search -> any -> ord|result|motivation genre|
|context L65|api.py|motivation genre -> context|read, generate|db, owner, book, write|guard not b -> select(LibraryBook).where -> select -> db.scalar -> Rejection -> db.execute|(b, sources, n, old, fingerprint)|motivation genre|
|read L108|api.py|related data edukkum|router.get(PATH)|book, user, db|context -> list -> blocked -> config -> bool|{'options': list(POLICIES), 'available': not blocked(config(), True), 'settings': old.settings if ol...|motivation genre|
|generate L121|api.py|motivation genre -> generate|router.post(PATH)|book, data, user, db|guard 'override' not in data.model_fields_set and old -> context -> data.model_dump -> config -> blocked -> build|{'result': old.result, 'cached': True} / {'result': result, 'cached': False}|motivation genre|

### backend/insights/core.py -> motivation genre

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|digest L129|core.py|repeatable fingerprint create pannum|resolve, add|x|sha256(json.dumps(x, sort_keys=Tr? -> sha256 -> json.dumps(x, sort_keys=True, def? -> json.dumps|sha256(json.dumps(x, sort_keys=True, default=str).encode()).hexdigest()|motivation genre|
|norm L133|core.py|consistent format-ku maathum|resolve, add|x|' '.join(unicodedata.normalize('N? -> ' '.join -> unicodedata.normalize('NFKC', x).? -> unicodedata.normalize|' '.join(unicodedata.normalize('NFKC', x).split()).casefold()|motivation genre|
|resolve L137|core.py|motivation genre -> resolve|motivation genre flow|book, docs|guard not clean or clean in seen or INJECTION.search(clean) -> set -> norm -> INJECTION.search -> seen.add -> sources.append|(sources, excluded)|motivation genre|
|resolve.add L143|core.py|validated result save pannum|resolve|kind, ref, trust, value, version|guard not clean or clean in seen or INJECTION.search(clean) -> norm -> INJECTION.search -> seen.add -> sources.append -> len|side effect / None|motivation genre|
|classify L231|core.py|genre signal kandupidikkum|build|sources, details|guard genre and s['id'] not in hits.setdefault(genre, []) -> set -> topics.update -> re.search -> re.escape -> re.findall|{'suggestion': primary, 'secondary': [] if conflict else ordered[1:], 'support': support, 'topics': ...|motivation genre|
|build L291|core.py|motivation genre -> build|motivation genre flow|title, sources, excluded, details, settings|guard re.search('exam/study/learn', goal, re.IGNORECASE) -> classify -> settings.get -> dict -> zip -> re.search|{'title': title, 'mode': 'Local rules' if sources else 'General encouragement', 'state': state, 'gen...|motivation genre|

### backend/insights/provider.py -> motivation genre

Classes / data types -> Choice

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|config L32|provider.py|motivation genre -> config|motivation genre flow|prefix|os.getenv -> value -> re.fullmatch -> int -> dict|os.getenv(prefix + k, '') / dict(key=os.getenv('SARVAM_API_KEY', ''), model=value('MODEL'), enabled=...|motivation genre|
|config.value L33|provider.py|motivation genre -> value|config, number|k|os.getenv|os.getenv(prefix + k, '')|motivation genre|
|config.number L36|provider.py|motivation genre -> number|config|k|value -> re.fullmatch -> int|int(v) if re.fullmatch('[0-9]{1,7}', v) else 0|motivation genre|
|blocked L65|provider.py|consent, config, budget gate check pannum|reserve, assist|p, consent|guard not consent -> p['key'].strip -> min|'Consent required' / 'Budget unavailable'|motivation genre|
|reserve L85|provider.py|call-ku mun cost othukkum|assist|engine, p, owner, book, key, consent, size, operation|guard blocked(p, consent) or not 0 &lt; size &lt;= (1500000 i? -> blocked -> engine.begin -> c.execute -> select -> func.pg_advisory_xact_lock|None / c.scalar(insert(ledger).values(request=uuid4(), owner=owner, book=book, fingerprint=key, term...|motivation genre|
|reserve.total L93|provider.py|motivation genre -> total|reserve|t|select -> func.sum -> func.coalesce -> c.scalar -> q.where|c.scalar(q.where(t.c.state != 'released') if t is ledger else q) or 0|motivation genre|
|transition L128|provider.py|usage state update pannum|assist|engine, request, before, after, receipt|guard (before, after) not in {('reserved', 'released'), ('res? -> engine.begin -> c.execute -> update(ledger).where(ledger.c.req? -> update(ledger).where -> update|side effect / None|motivation genre|
|payload L145|provider.py|motivation genre -> payload|assist|options, p|json.dumps({'model': MODEL, 'max_? -> json.dumps -> Choice.model_json_schema|json.dumps({'model': MODEL, 'max_tokens': p['max_tokens'], 'reasoning_effort': None, 'messages': [{'...|motivation genre|
|parse_response L170|provider.py|motivation genre -> parse response|assist|raw, options|guard len(raw) > 16384 -> len -> json.loads -> Choice.model_validate_json -> options.get -> data.get|(answer, receipt)|motivation genre|
|assist L191|provider.py|motivation genre -> assist|motivation genre flow|engine, p, owner, book, key, consent, result, transport|guard reason -> blocked -> g['references'].items -> payload -> reserve -> len|reason / None|motivation genre|

### backend/insights/schema.py -> motivation genre

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|schema.py|schema structure define/change pannum|motivation genre flow|meta|c -> sa.DateTime -> sa.func.now -> sa.Table -> sa.String|c('updated', sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()) / (snapshot, ...|motivation genre|
|tables.stamp L8|schema.py|repeatable fingerprint create pannum|tables|...|c -> sa.DateTime -> sa.func.now|c('updated', sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now())|motivation genre|

### backend/learning.py -> gaps

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|summary L20|learning.py|records-la irundhu display data calculate pannum|project|records|guard values[-2:] == [False, False] -> len -> set -> sum|{'status': status, 'attempts': len(records), 'scored': len(values), 'correct': sum(values), 'recent'...|gaps|
|project L52|learning.py|records-la irundhu display data calculate pannum|learning|items, past, fiction|guard c -> candidate -> NEEDS.fullmatch -> concepts.setdefault -> w.casefold -> links.append|{'concepts': results, 'relations': links, 'timeline': timeline, 'story': fiction, 'recap': items[:5]...|gaps|
|learning L122|learning.py|gaps -> learning|router.post('/learning')|book, q, user, db|lock -> facts -> project -> history -> story|project(items, history(db, owner, book, q, items), story(db, owner, book))|gaps|

### backend/localdb.py -> DB setup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|names L17|localdb.py|DB setup -> names|local_url, provision|target|guard target not in TARGETS -> ValueError|(name, name + '_owner', name + '_app')|DB setup|
|local_url L24|localdb.py|DB setup -> local url|DB setup flow|target, owner|names -> URL.create -> (ROOT / role).read_text().strip -> (ROOT / role).read_text|URL.create('postgresql+psycopg', username=role, password=(ROOT / role).read_text().strip(), host=HOS...|DB setup|
|provision L37|localdb.py|DB setup -> provision|DB setup flow|...|guard not (ROOT / 'pgdata' / 'PG_VERSION').exists() -> (ROOT / 'pgdata' / 'PG_VERSION').? -> RuntimeError -> psycopg.connect -> (ROOT / 'pg-password').read_text(? ?...|psycopg.connect(host=HOST, port=PORT, dbname=db, user='foundation', password=(ROOT / 'pg-password')....|DB setup|
|provision.connect L41|localdb.py|DB setup -> connect|provision|db|psycopg.connect -> (ROOT / 'pg-password').read_text(? -> (ROOT / 'pg-password').read_text|psycopg.connect(host=HOST, port=PORT, dbname=db, user='foundation', password=(ROOT / 'pg-password')....|DB setup|

### backend/main.py -> app startup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|reject L42|main.py|app startup -> reject|create_app, invalid, http_error|request, status, code, message|Error -> JSONResponse -> body.model_dump|JSONResponse(body.model_dump(mode='json'), status_code=status)|app startup|
|create_app L47|main.py|app startup -> create app|app startup flow|config|guard app.state.engine is not None -> Settings.load -> app.state.engine.dispose -> FastAPI -> Search -> OpenLibrary|reject(request, 422, 'invalid_reading', 'Check the range, duration, date and confirmation.') / app|app startup|
|create_app.lifespan L51|main.py|app startup -> lifespan|app startup flow|app|guard app.state.engine is not None -> app.state.engine.dispose|side effect / None|app startup|
|create_app.invalid L73|main.py|app startup -> invalid|app.exception_handler(RequestValidationError)|request, exc|guard request.url.path.startswith('/api/v1/reading') -> request.url.path.startswith -> reject -> exc.errors -> str|reject(request, 422, 'invalid_reading', 'Check the range, duration, date and confirmation.') / rejec...|app startup|
|create_app.http_error L119|main.py|app startup -> http error|app.exception_handler(HTTPException)|request, exc|reject|reject(request, exc.status_code, 'request_error', 'Request not supported.')|app startup|
|create_app.denied L125|main.py|app startup -> denied|app.exception_handler(Rejection)|request, exc|reject|reject(request, exc.status, exc.code, exc.message)|app startup|
|create_app.guarded L128|main.py|app startup -> guarded|create_app, boundary|request, call_next|guard request.url.path.startswith('/api/') -> request.url.path.startswith -> request.headers.getlist -> reject -> request.headers.get -> bool|reject(request, 403, 'origin', 'Request not allowed.') / await call_next(request)|app startup|
|create_app.boundary L183|main.py|app startup -> boundary|app.middleware('http')|request, call_next|guard request.method == 'POST' and request.url.path.endswith(? -> uuid4 -> request.url.path.endswith -> app.state.uploads.locked -> reject -> asyncio.timeout|reject(request, 429, 'busy', 'Uploads busy. Try again shortly.') / response|app startup|
|create_app.health L220|main.py|app startup -> health|app.get('/health')|...|direct result|dict[str, str]|app startup|

### backend/memory.py -> recall

Classes / data types -> Window, Review

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|replay L35|memory.py|events thirumba apply pannum|project|rows, now|guard not card -> str -> Card -> int -> digest -> scheduler.review_card|{'revision': len(rows), 'last': str(active[-1].id) if active else None, 'reviews': len(active), 'fai...|recall|
|budget L62|memory.py|recall -> budget|memory|plan, now, minutes|guard not plan -> now.astimezone(ZoneInfo(plan.inpu? -> now.astimezone -> ZoneInfo -> plan.result['capacity'].get -> sum|minutes / max(0, min(minutes, (cap - used) // 60))|recall|
|queue L77|memory.py|time budget-kulla review terms select pannum|memory|cards, minutes, now|ready.sort|[x['term'] for x in ready[:minutes // 2]]|recall|
|project L83|memory.py|records-la irundhu display data calculate pannum|memory|db, owner, book, q, concepts, now|db.execute(select(events).where(e? -> db.execute -> select(events).where(events.c.own? -> select(events).where -> select|cards|recall|
|memory L120|memory.py|recall -> memory|router.post('')|book, q, user, db|learning -> datetime.now -> budget -> latest -> project|{'cards': cards, 'minutes': minutes, 'queue': queue(cards, minutes, now), 'model': VERSION}|recall|
|rate L135|memory.py|validated result save pannum|router.post('/rate')|book, q, user, db|guard not prev or (q.rating is None) == (q.undo is None) -> memory -> next -> Rejection -> q.model_dump -> db.execute(select(events).where(e...|result / memory(book, q, user, db)|recall|

### backend/memory_schema.py -> recall

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|memory_schema.py|schema structure define/change pannum|recall flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('review_events', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_ke...|recall|

### backend/models.py -> table mapping

Classes / data types -> Base, LibraryBook, User, LoginSession

### backend/planner/api.py -> reading calendar

Classes / data types -> Preview, Confirm, Version

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|latest L46|api.py|related data edukkum|compute|db, owner|db.execute(select(plans).where(pl? -> db.execute -> select(plans).where(plans.c.owner? -> select(plans).where -> select|db.execute(select(plans).where(plans.c.owner == owner).order_by(plans.c.sequence.desc()).limit(1)).f...|reading calendar|
|history L56|api.py|related data edukkum|router.get('')|user, db|older|list[Version]|reading calendar|
|older L61|api.py|reading calendar -> older|router.get('/older/{before}')|before, user, db|guard before is not None -> select(plans).where -> select -> q.where -> Version.model_validate -> db.execute|list[Version]|reading calendar|
|detail L72|api.py|related data edukkum|router.get('/{version}')|version, user, db|guard not row -> db.execute(select(plans).where(pl? -> db.execute -> select(plans).where -> select -> Rejection|Version|reading calendar|
|conflict L81|api.py|reading calendar -> conflict|check_revision, confirm|message|Rejection|side effect / None|reading calendar|
|check_revision L85|api.py|input correct-aa irukka check pannum|compute|data, old|guard data.start &lt; data.local_today() -> data.local_today -> Rejection -> conflict -> RequestPlan.model_validate -> any|side effect / None|reading calendar|
|extent L109|api.py|reading calendar -> extent|compute|db, owner, b, g, notes|guard g.unit == 'page' -> notes.append -> db.execute(select(d.kind, d.versi? -> db.execute -> select(d.kind, d.version, d.check? -> select|(g.total or b.pages, 'Reader boundary' if g.total else b.origin + ' metadata, verify edition') / (g....|reading calendar|
|compute L156|api.py|reading calendar -> compute|calculate|db, owner, data|guard saved -> latest -> check_revision -> set -> context -> owned.add|(Result(status='insufficient', jobs=jobs, capacity={}, issues=missing), old) / (plan(data, jobs, own...|reading calendar|
|signature L210|api.py|repeatable fingerprint create pannum|preview, confirm|owner, data, result, expires, db|list -> db.scalars -> select(reading_events.c.id).where? -> select(reading_events.c.id).where -> select|hmac.digest(SECRET, content.encode(), 'sha256').hex()|reading calendar|
|calculate L233|api.py|reading calendar -> calculate|preview, confirm|db, owner, data|guard not LIMIT.acquire(False) -> LIMIT.acquire -> Rejection -> compute -> LIMIT.release|compute(db, owner, data)|reading calendar|
|preview L243|api.py|save panna mun result kaattum|router.post('/preview')|data, user, db|guard result.status != 'feasible' -> calculate -> Preview -> int -> time.time -> signature|Preview|reading calendar|
|confirm L257|api.py|verified preview persist pannum|router.post('/confirm', status_code=201)|data, user, db|guard data.expires &lt;= time.time() or result.status != 'fea? -> db.execute -> select -> func.pg_advisory_xact_lock -> calculate -> time.time|Version|reading calendar|
|sources L303|api.py|reading calendar -> sources|router.get('/sources/{book}')|book, user, db|guard saved -> context -> saved.settings.get -> db.execute -> select(d.id, d.kind, d.name, d.re? -> select|dict|reading calendar|

### backend/planner/domain.py -> reading calendar

Classes / data types -> Input, Goal, RequestPlan, Job, Slot

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Goal.dates L53|domain.py|reading calendar -> dates|date_input|cls, v|guard v is not None and type(v) is not date and (not isinstan? -> type -> isinstance -> re.fullmatch -> ValueError|v|reading calendar|
|Goal.valid L66|domain.py|reading calendar -> valid|reading calendar flow|self|guard (self.unit == 'page') != (self.document is None) -> ValueError -> bool|self|reading calendar|
|RequestPlan.date_input L97|domain.py|reading calendar -> date input|reading calendar flow|cls, v|Goal.dates|Goal.dates(v)|reading calendar|
|RequestPlan.valid L101|domain.py|reading calendar -> valid|reading calendar flow|self|guard any((ord(c) &lt; 32 for c in self.reason)) -> any -> ord -> ValueError -> ZoneInfo -> timedelta|self|reading calendar|
|RequestPlan.local_today L135|domain.py|reading calendar -> local today|reading calendar flow|self|datetime.now(ZoneInfo(self.timezo? -> datetime.now -> ZoneInfo|datetime.now(ZoneInfo(self.timezone)).date()|reading calendar|
|Job.cost L161|domain.py|reading calendar -> cost|reading calendar flow|self|direct result|self.read + self.assess + self.revise|reading calendar|
|Job.remaining L165|domain.py|reading calendar -> remaining|reading calendar flow|self|direct result|self.total - self.offset if self.state == 'active' else 0|reading calendar|
|estimate L169|domain.py|workload/speed kanakku|reading calendar flow|goal, start, total, title, genre, basis, source, edition, notes|guard goal.unit == 'epub' -> ValueError -> timedelta -> Job -> list|Job(book=goal.book, title=title, genre=genre, basis=basis, source=source, edition=edition, unit=goal...|reading calendar|
|Slot.seconds L240|domain.py|reading calendar -> seconds|reading calendar flow|self|direct result|self.reading + self.assessment + self.revision|reading calendar|

### backend/planner/engine.py -> reading calendar

Classes / data types -> Result

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|allocate L24|engine.py|time slots find pannum|verified, alternatives, plan|jobs, calendar, peak|guard not left[j.book] or day &lt; j.first -> calendar.items -> min -> slots.append -> Slot -> any|None / None if any(left.values()) else slots|reading calendar|
|small_search L54|engine.py|time slots find pannum|plan|jobs, cap, budget|guard units is None -> list -> range -> sum -> len -> cap.values|None / rows|reading calendar|
|small_search.search L67|engine.py|reading calendar -> search|small_search|i|guard i == len(units) -> len -> range -> placed.append -> search -> placed.pop|True / False|reading calendar|
|proofs L113|engine.py|reading calendar -> proofs|plan|jobs, cap|guard j.remaining > sum((v // j.cost for v in window)) -> cap.items -> sum -> reasons.append -> sorted|reasons|reading calendar|
|verified L134|engine.py|reading calendar -> verified|alternatives|jobs, cap, owned|allocate -> validate|slots is not None and (not validate(jobs, cap, slots, owned))|reading calendar|
|alternatives L139|engine.py|time slots find pannum|plan|jobs, cap, extended, owned|guard verified(jobs, extra(high), owned) -> min -> cap.items -> verified -> extra -> options.append|{d: min(86400, v + 60 * m) if v else 0 for d, v in cap.items()} / options|reading calendar|
|alternatives.extra L142|engine.py|reading calendar -> extra|alternatives|m|min -> cap.items|{d: min(86400, v + 60 * m) if v else 0 for d, v in cap.items()}|reading calendar|
|plan L174|engine.py|reading calendar -> plan|reading calendar flow|req, jobs, owned|guard not reasons and slots is None -> sorted -> str -> max -> timedelta -> range|(seconds + count * 60 - 1) // (count * 60) if count else None / result|reading calendar|
|plan.avg L188|engine.py|reading calendar -> avg|plan|seconds, count|direct result|(seconds + count * 60 - 1) // (count * 60) if count else None|reading calendar|

### backend/planner/schema.py -> reading calendar

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|schema.py|schema structure define/change pannum|reading calendar flow|meta|sa.Table -> c -> sa.ForeignKey -> sa.DateTime -> sa.func.now|(versions, members)|reading calendar|

### backend/planner/validator.py -> reading calendar

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|validate L7|validator.py|input correct-aa irukka check pannum|reading calendar flow|jobs, capacity, slots, owned, request|guard len(by_id) != len(jobs) or set(by_id) != owned -> set -> Counter -> len -> issues.add -> by_id.get|sorted(issues)|reading calendar|

### backend/practice.py -> teach-back

Classes / data types -> Practice, Answer

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|assess L40|practice.py|answer structure check pannum|answer|term, key, recall, response|set -> re.findall -> response.casefold -> bool -> len|{'recall': recall.strip().casefold() == key, 'application': result, 'feedback': 'Check the proposed ...|teach-back|
|follow L79|practice.py|teach-back -> follow|answer|term, response|rank -> int -> scores.argmax|(options[int(scores.argmax())], 'local MiniLM and lexical ranking') / (options[1], 'fixed fallback')|teach-back|
|context L92|practice.py|teach-back -> context|practice, answer|db, user, book, q|guard q.final and (not complete) -> learning -> next -> status -> Rejection -> project|(bank, past, coverage)|teach-back|
|practice L131|practice.py|teach-back -> practice|router.post('/practice')|book, q, user, db|guard not bank -> context -> db.scalar -> select(insights.c.settings).where -> select -> settings.get|dict|teach-back|
|practice.priority L157|practice.py|teach-back -> priority|teach-back flow|ref|sum|(sum((p['ref'] == ref and p['final'] == q.final for p in past)), card['term'] not in gaps, card['est...|teach-back|
|answer L204|practice.py|teach-back -> answer|router.post('/practice/answer')|book, q, user, db|guard q.ref not in bank or not q.response.strip() or '\x00' i? -> context -> q.response.strip -> Rejection -> digest -> q.model_dump|dict|teach-back|

### backend/practice_schema.py -> teach-back

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|practice_schema.py|schema structure define/change pannum|teach-back flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('teachbacks', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_key=T...|teach-back|

### backend/quiz.py -> checkpoint

Classes / data types -> Scope, Checkpoint, Response

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|facts L44|quiz.py|usable evidence edukkum|review|db, owner, book, q|guard library(db, owner, book)[1] != q.edition -> library -> Rejection -> Query -> corpus -> UNSAFE.search|result / result|checkpoint|
|history L68|quiz.py|related data edukkum|review|db, owner, book, q, items|db.execute -> select(attempts).where(attempts.c? -> select(attempts).where -> select -> r.at.isoformat|[r.result / {'at': r.at.isoformat()} for r in rows if r.result['ref'] in valid]|checkpoint|
|count L85|quiz.py|checkpoint -> count|candidate, review|db, owner, book, q, items|guard not items -> e.payload.get -> current -> any -> sum -> str|0 / len({v['unit'] for v in items})|checkpoint|
|difficulty L111|quiz.py|past result vachu level select pannum|review|past|guard not scores ...|'standard' / 'challenge' if scores[-2:] == [True, True] else 'standard'|checkpoint|
|candidate L120|quiz.py|checkpoint -> candidate|validate, review|item, form, genre, level|guard len(terms) &lt; 2 -> list -> dict.fromkeys -> w.casefold -> re.findall -> w.lower|None / {'id': digest([item['stamp'], prompt.casefold(), form]), 'ref': item['ref'], 'unit': item['un...|checkpoint|
|validate L184|quiz.py|input correct-aa irukka check pannum|review|item, c|guard c is None or c != candidate(item, c['form'], c['genre']? -> candidate -> ValueError|side effect / None|checkpoint|
|score L189|quiz.py|match quality evaluate pannum|submit|c, response, method|guard method == 'skip' -> response.strip -> Rejection -> response.strip().casefold|(None, 'Skipped. No inference.') / (correct, ('Correct. ' if correct else 'Compare your answer with ...|checkpoint|
|review L202|quiz.py|checkpoint -> review|preview, submit|db, owner, book, q|guard q.focus -> facts -> history -> count -> difficulty -> db.scalar|(question, {'history': past, 'eligible': progress, 'level': level, 'question': {k: v for k, v in que...|checkpoint|
|preview L263|quiz.py|save panna mun result kaattum|router.post('/quiz')|book, q, user, db|review|review(db, user[0].id, book, q)[1]|checkpoint|
|submit L268|quiz.py|validated result save pannum|router.post('/quiz/answer')|book, q, user, db|guard not q.confirmed -> lock -> review -> Rejection -> score -> db.execute|status / review(db, owner, book, q)[1]|checkpoint|

### backend/quiz_schema.py -> checkpoint

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|table L5|quiz_schema.py|schema structure define/change pannum|checkpoint flow|meta|sa.Table -> c -> sa.String -> sa.DateTime -> sa.func.clock_timestamp|sa.Table('quiz_attempts', meta, c('owner', sa.Uuid, primary_key=True), c('book', sa.Uuid, primary_ke...|checkpoint|

### backend/reading/api.py -> progress

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|library L26|api.py|progress -> library|status, open_file, content|db, owner, book|guard not b -> db.scalar -> select(LibraryBook).where -> select -> Rejection -> digest|(b, digest([owner, b.id, b.title, b.isbn, b.record, b.details.get('edition'), b.pages]))|progress|
|lock L37|api.py|progress -> lock|move, record, revise|db, owner|db.execute -> select -> func.pg_advisory_xact_lock|side effect / None|progress|
|resource L41|api.py|progress -> resource|open_file, content, move|db, owner, book, doc, edition|guard not row -> db.execute(select(d).where(d.c.id? -> db.execute -> select(d).where -> select -> d.c.kind.in_|(row, {'id': doc, 'stamp': digest([edition, doc, row.version, row.checksum]), 'kind': row.kind, 'cou...|progress|
|check_location L104|api.py|input correct-aa irukka check pannum|open_file, content, move|meta, sections, unit, block|guard not 1 &lt;= unit &lt;= meta['count'] or not 0 &lt;= blo? -> len -> Rejection|side effect / None|progress|
|rows L111|api.py|progress -> rows|current, record|db, owner, book|db.execute(select(events).where(e? -> db.execute -> select(events).where(events.c.own? -> select(events).where -> select|db.execute(select(events).where(events.c.owner == owner, events.c.book == book).order_by(events.c.at...|progress|
|current L119|api.py|identity illa access scope check pannum|status, revise|db, owner, book, edition|effective -> rows|effective([x for x in rows(db, owner, book) if x.payload['edition'] == edition])|progress|
|compatible L125|api.py|progress -> compatible|status, revise|active, job|guard job['unit'] != 'page' -> job['source'].split -> UUID -> next -> x.payload.get -> int|aggregate(active, job['total'], document, key)|progress|
|status L144|api.py|progress -> status|summary, record|db, owner, book|guard file.state == 'failed' and file.kind == 'epub' -> library -> current -> aggregate -> db.execute -> select(d.c.id, d.c.kind, d.c.name...|{'edition': edition, 'physical': physical, 'sources': sources, 'target': target, 'claims': [{'id': x...|progress|
|summary L224|api.py|records-la irundhu display data calculate pannum|router.get('')|book, user, db|status|dict|progress|
|open_file L229|api.py|progress -> open file|router.get('/files/{doc}')|book, doc, user, db|guard saved and saved.stamp == meta['stamp'] -> library -> resource -> db.execute(select(pos).where(pos.? -> db.execute -> select(pos).where|dict|progress|
|content L252|api.py|progress -> content|router.get('/files/{doc}/{unit}')|book, doc, unit, request, user, db|guard 'range' in request.headers -> library -> resource -> Rejection -> check_location -> dict|dict|progress|
|move L273|api.py|progress -> move|router.post('/files/{doc}/position')|book, doc, data, user, db|guard data.stamp != meta['stamp'] or data.revision != (existi? -> lock -> library -> resource -> check_location -> db.execute(select(pos).where(pos....|dict|progress|
|record L304|api.py|validated result save pannum|router.post('/events')|book, data, user, db|guard prior -> lock -> library -> data.model_dump -> rows -> next|dict|progress|
|revise L388|api.py|progress -> revise|router.post('/revision')|book, user, db|guard not old -> lock -> library -> latest -> Rejection -> RequestPlan.model_validate|dict|progress|

### backend/reading/domain.py -> progress

Classes / data types -> Input, Move, Claim, Undo

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|Claim.check L40|domain.py|input correct-aa irukka check pannum|progress flow|self|guard not self.confirmed or self.last &lt; self.first or self? -> datetime.now(UTC).date -> timedelta -> datetime.now|self|progress|
|validate_claim L68|domain.py|input correct-aa irukka check pannum|progress flow|data, edition, total, resource, existing|guard data.edition != edition -> Rejection -> p.get -> max -> min|'physical' / resource['kind']|progress|
|coverage L108|domain.py|overlap merge panni unique units kanakku|aggregate|ranges, total|guard merged and start &lt;= merged[-1][1] + 1 -> sorted -> max -> merged.append -> sum -> unread.append|{'ranges': merged, 'unique': count, 'continuous': merged[0][1] if merged and merged[0][0] == 1 else ...|progress|
|effective L135|domain.py|withdrawn claims exclude pannum|progress flow|rows|direct result|[r for r in rows if not r.undo and r.id not in removed]|progress|
|aggregate L140|domain.py|overlap merge panni unique units kanakku|progress flow|rows, total, doc, stamp|guard doc is not None -> ranges.append -> r.payload.get -> min -> coverage|coverage(ranges, total)|progress|
|pace L156|domain.py|workload/speed kanakku|progress flow|row|guard seconds &lt; 60 or not seconds &lt;= 3600 * n &lt;= 240? -> p.get|None / {'units': n, 'seconds': seconds, 'per_hour': 3600 * n // seconds, 'source': 'visible interact...|progress|

### backend/reading/schema.py -> progress

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|schema.py|schema structure define/change pannum|progress flow|meta|c -> sa.String -> sa.DateTime -> sa.func.now -> sa.ForeignKeyConstraint|[c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullable=False), c('stamp', sa.String(64), ...|progress|
|tables.shared L8|schema.py|progress -> shared|tables|...|c -> sa.String -> sa.DateTime -> sa.func.now -> sa.ForeignKeyConstraint|[c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullable=False), c('stamp', sa.String(64), ...|progress|

### backend/recovery.py -> return recap

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|journey L20|recovery.py|return recap -> journey|recovery|db, owner, book|db.scalar -> select(plans.c.inputs).join(plan_? -> select(plans.c.inputs).join -> select -> plans.c.sequence.desc|next((g['state'] for g in (data or {}).get('books', []) if g['book'] == str(book)), 'active')|return recap|
|eligibility L38|recovery.py|recap offer varanuma decide pannum|recovery|info, state, today|guard any((c['remaining'] == 0 for c in [info['physical'], *[? -> any -> datetime.fromisoformat(str(r['day? -> datetime.fromisoformat -> str -> max|{'state': state, 'days': gap, 'offer': bool(state == 'active' and gap and (gap >= 7))}|return recap|
|recovery L54|recovery.py|return recap -> recovery|router.get('/recovery')|book, user, db|guard not r['offer'] -> lock -> status -> datetime.now -> eligibility -> journey|dict|return recap|

### backend/repository.py -> account lookup

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|by_email L6|repository.py|account lookup -> by email|account lookup flow|db, email|db.scalar -> select(User).where -> select|db.scalar(select(User).where(User.email == email))|account lookup|
|principal L10|repository.py|identity illa access scope check pannum|account lookup flow|db, key|db.execute(select(User, LoginSess? -> db.execute -> select(User, LoginSession).join(L? -> select(User, LoginSession).join -> select|db.execute(select(User, LoginSession).join(LoginSession, User.id == LoginSession.user_id).where(Logi...|account lookup|
|revoke L23|repository.py|session close pannum|account lookup flow|db, user_id, key|db.execute -> update(LoginSession).where(LoginS? -> update(LoginSession).where -> update -> LoginSession.revoked_at.is_|side effect / None|account lookup|

### backend/retrieval.py -> source search

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|model L26|retrieval.py|source search -> model|embed, pieces|...|guard sha256((ROOT / name).read_bytes()).hexdigest() != expec? -> HASHES.items -> sha256((ROOT / name).read_bytes()? -> sha256 -> (ROOT / name).read_bytes -> ValueEr...|(t, ort.InferenceSession(str(ROOT / 'model_quint8_avx2.onnx'), opt, providers=['CPUExecutionProvider...|source search|
|embed L40|retrieval.py|text-a vector-aa maathum|rank|texts|model -> range -> len -> t.encode_batch -> np.array|np.vstack(result)|source search|
|pieces L63|retrieval.py|usable evidence edukkum|source search flow|text, width, overlap|guard text[a:b].strip() -> model()[0].encode -> model -> range -> len -> min|side effect / None|source search|
|words L75|retrieval.py|source search -> words|bm25|text|re.findall -> text.casefold|[x for x in re.findall('[\\w\\u0b80-\\u0bff]+', text.casefold()) if x not in ['the', 'for', 'and', '...|source search|
|bm25 L112|retrieval.py|match quality evaluate pannum|rank|query, texts|Counter -> words -> sum -> len -> c.values|scores|source search|
|rank L129|retrieval.py|match quality evaluate pannum|source search flow|question, texts|guard metric[k] > 0 -> embed -> bm25 -> np.zeros -> len -> enumerate|(lex, dense, combined)|source search|

### backend/routes.py -> auth HTTP

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|settings L19|routes.py|auth HTTP -> settings|current, ready, login|request|direct result|request.app.state.settings|auth HTTP|
|current L23|routes.py|identity illa access scope check pannum|auth HTTP flow|request, db|identity.authenticate -> request.cookies.get -> settings|identity.authenticate(db, request.cookies.get(settings(request).cookie, ''))|auth HTTP|
|throttled L30|routes.py|request limit check pannum|register, login|request, data|security.limit|security|auth HTTP|
|ready L37|routes.py|auth HTTP -> ready|router.get('/health/ready')|db, request, response|guard settings(request).environment == 'test' -> db.execute -> select(table.id).limit -> select -> settings -> Status|Status|auth HTTP|
|register L46|routes.py|account create pannum|router.post('/auth/register', status_code=202)|data, request, db|identity.register -> throttled -> Status|Status|auth HTTP|
|login L52|routes.py|identity illa access scope check pannum|router.post('/auth/login')|data, request, response, db|settings -> identity.login -> throttled -> request.cookies.get -> response.set_cookie|Account|auth HTTP|
|me L74|routes.py|auth HTTP -> me|router.get('/auth/me')|principal|Account.model_validate|Account|auth HTTP|
|logout L79|routes.py|session close pannum|router.post('/auth/logout')|request, response, db, principal, payload|identity.logout -> settings -> response.delete_cookie -> Status|Status|auth HTTP|

### backend/security.py -> password safety

Classes / data types -> Security

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|digest L12|security.py|repeatable fingerprint create pannum|limit|token|sha256(token.encode()).digest -> sha256 -> token.encode|sha256(token.encode()).digest()|password safety|
|Security.__init__ L17|security.py|password safety -> init|password safety flow|self|PasswordHasher -> self.hasher.hash -> token_urlsafe -> Lock|side effect / None|password safety|
|Security.verify L25|security.py|input correct-aa irukka check pannum|password safety flow|self, encoded, password|self.hasher.verify|self.hasher.verify(encoded or self.dummy, password) / False|password safety|
|Security.limit L31|security.py|request limit check pannum|password safety flow|self, ip, email|guard n >= limit or len(self.attempts) >= 4096 -> monotonic -> self.attempts.items -> digest -> self.attempts.get -> len|side effect / None|password safety|

### backend/speech.py -> audio

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|validate L10|speech.py|input correct-aa irukka check pannum|transcribe, speak|raw, limit|guard len(raw) > 1500000 -> len -> ValueError -> wave.open -> io.BytesIO -> f.getnframes|(out.getvalue(), n / f.getframerate())|audio|
|call L32|speech.py|audio -> call|transcribe, speak|key, operation, transport|guard len(data) > 2500000 -> channel -> client.stream -> response.raise_for_status -> bytearray -> response.iter_bytes|json.loads(data)|audio|
|transcribe L53|speech.py|audio -> transcribe|audio flow|key, raw, lang, transport|guard lang not in ('en-IN', 'ta-IN', 'mixed') -> call -> validate -> isinstance -> text.strip -> len|text.strip()|audio|
|speak L80|speech.py|audio -> speak|audio flow|key, text, lang, voice, transport|guard lang not in ('ta-IN', 'en-IN') or not 1 &lt;= len(text)? -> len -> call -> validate -> base64.b64decode|validate(base64.b64decode(audio, validate=True), 30)[0]|audio|

### backend/study.py -> notebook timer

Classes / data types -> Action, Note

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|reject L23|study.py|notebook timer -> reject|session, anchor, save|message|Rejection|side effect / None|notebook timer|
|scoped L27|study.py|notebook timer -> scoped|live, session, save|table, owner, book|select(table).where -> select|select(table).where(table.c.owner == owner, table.c.book == book)|notebook timer|
|instant L31|study.py|notebook timer -> instant|live, session, save|db|db.scalar -> select -> func.clock_timestamp|db.scalar(select(func.clock_timestamp()))|notebook timer|
|intervals L35|study.py|notebook timer -> intervals|notebook|timeline, now|guard state in totals -> enumerate -> len -> max -> int -> totals.items|{k: int(v) for k, v in totals.items()}|notebook timer|
|history L44|study.py|related data edukkum|live, session, notebook|row, now|guard row.state == 'active' and now >= row.updated.timestamp(? -> list -> row.updated.timestamp -> line.append|line|notebook timer|
|live L51|study.py|notebook timer -> live|save|db, owner, book, mode|guard r and (not mode or mode == r.mode) and (history(r, inst? -> db.execute(scoped(s, owner, book)? -> db.execute -> scoped(s, owner, book).where -> scoped -> histo...|r.id / None|notebook timer|
|session L70|study.py|notebook timer -> session|router.post('/session')|book, data, user, db|guard data.action == 'start' -> lock -> library -> instant -> at.timestamp -> db.execute(scoped(s, owner, book)...|{'id': r.id} / {'id': data.id}|notebook timer|
|anchor L171|study.py|notebook timer -> anchor|save|db, owner, b, data, edition|guard data.edition != edition -> data.model_dump -> reject -> resource -> check_location -> a.update|a|notebook timer|
|concepts L245|study.py|notebook timer -> concepts|similar|body|aliases.get -> re.findall -> body.casefold|{aliases.get(w, w) for w in re.findall('\\w+', body.casefold()) if w not in {'a', 'the', 'in', 'and'...|notebook timer|
|similar L269|study.py|match quality evaluate pannum|save|a, b|concepts -> bool -> len|bool(x) and (x == y or (len(x & y) >= 3 and len(x & y) / len(x / y) >= 0.65))|notebook timer|
|save L275|study.py|validated result save pannum|router.post('/notes')|book, data, user, db|guard '\x00' in str(data) or any(('\x00' in v for v in (data.? -> lock -> library -> any -> str -> reject|{'id': key, 'similar': [v.id for v in notes if v.id != key and similar(v.body, data.body)]}|notebook timer|
|remove L325|study.py|saved entry remove pannum|router.post('/notes/{key}/delete/{revision}')|book, key, revision, user, db|guard not db.execute(delete(n).where(n.c.owner == owner, n.c.? -> lock -> library -> db.execute -> delete(n).where -> delete|{'deleted': True}|notebook timer|
|notebook L357|study.py|notebook timer -> notebook|router.get('')|book, user, db|guard ok and a['document'] -> library -> db.execute -> scoped(n, owner, book).order_by -> n.c.created.desc -> scoped|{'notes': notes, 'sessions': sessions}|notebook timer|

### backend/study_schema.py -> notebook timer

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|tables L5|study_schema.py|schema structure define/change pannum|notebook timer flow|meta|c -> sa.CheckConstraint -> sa.ForeignKeyConstraint -> sa.DateTime -> sa.func.clock_timestamp|[c('id', sa.Uuid, primary_key=True), c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullabl...|notebook timer|
|tables.shared L8|study_schema.py|notebook timer -> shared|tables|...|c -> sa.CheckConstraint -> sa.ForeignKeyConstraint -> sa.DateTime -> sa.func.clock_timestamp|[c('id', sa.Uuid, primary_key=True), c('owner', sa.Uuid, nullable=False), c('book', sa.Uuid, nullabl...|notebook timer|

### backend/transport.py -> provider network

Classes / data types -> module functions

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|snapshot L13|transport.py|provider network -> snapshot|provider network flow|...|v.copy -> health.items|{k: v.copy() for k, v in health.items()}|provider network|
|channel L19|transport.py|provider network -> channel|provider network flow|service|guard options.get('trust_env', True) or options.get('follow_r? -> options.get -> ValueError -> isinstance -> httpx.Timeout -> all|side effect / None|provider network|
|channel.receive L29|transport.py|provider network -> receive|provider network flow|response|direct result|side effect / None|provider network|

### backend/tutor.py -> book answer

Classes / data types -> Query, Pick

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|story L43|tutor.py|book answer -> story|corpus|db, owner, book|guard not r -> db.execute(select(insights).where? -> db.execute -> select(insights).where -> select -> r.settings.get|False / genre in ('Fiction', 'Fantasy', 'Science fiction')|book answer|
|corpus L55|tutor.py|usable evidence edukkum|ask|db, owner, book, q|guard q.entry -> story -> str -> db.execute(select(notes).where(no? -> db.execute -> select(notes).where|side effect / None|book answer|
|build L157|tutor.py|book answer -> build|ask|stream|guard UNSAFE.search(text) or not text.strip() -> UNSAFE.search -> text.strip -> pieces -> len -> meta.get|result / result|book answer|
|supports L199|tutor.py|book answer -> supports|retrieve, ask|question, line|all -> re.search|all((not re.search(k, question, re.IGNORECASE) or re.search(v, line, re.IGNORECASE) for k, v in ATTR...|book answer|
|retrieve L206|tutor.py|book answer -> retrieve|ask|q, items|guard not items or UNSAFE.search(q.question) or re.search('sp? -> UNSAFE.search -> re.search -> rank -> q.question.strip().casefold -> q.question.strip|[] / hits[:3]|book answer|
|sentences L249|tutor.py|usable evidence edukkum|retrieve, check, ask|text|v.strip -> re.split|[v.strip() for v in re.split('(?&lt;=[.?!])\\s+/\\n+', text) if v.strip()]|book answer|
|check L253|tutor.py|input correct-aa irukka check pannum|external_pick|pick, hits|guard pick.uncertain -> sentences -> UNSAFE.search -> ValueError|None / (hit, pick.sentence)|book answer|
|external_pick L266|tutor.py|book answer -> external pick|ask|engine, owner, book, q, hits, config, transport|guard not q.external or provider.blocked(config, q.consent) o? -> provider.blocked -> any -> h.get -> json.dumps -> Pick.model_json_schema|None / result or False|book answer|
|explain L368|tutor.py|book answer -> explain|ask|text, q|guard q.level == 'direct' -> re.fullmatch -> text.rstrip -> match.groups -> verb.casefold -> relation.startswith|'ஆதாரத்தில் உள்ள வரி' if tamil else 'From the cited passage' / hint|book answer|
|ask L437|tutor.py|book answer -> ask|router.post('/ask')|book, q, user, db|guard edition != q.edition -> lock -> library -> Rejection -> q.question.strip -> retrieve|gap / {'mode': 'Sarvam selection' if candidate else 'Local extractive', 'answer': explain(line, q), ...|book answer|

### backend/voice.py -> spoken help

Classes / data types -> Voice, Clip, Translation, Speak

|Function + line|File|Purpose|Eppo|Input|Logic|Output|Feature|
|---|---|---|---|---|---|---|---|
|authorize L45|voice.py|identity illa access scope check pannum|listen, translate, playback|db, user, book, data|guard library(db, owner, book)[1] != data.edition or not data? -> library -> Rejection|owner|spoken help|
|send L52|voice.py|spoken help -> send|listen, translate, playback|request, db, owner, book, operation, data, value, fn|guard stub is not None -> getattr -> fn -> provider.config -> provider.blocked -> Rejection|fn('fixture', stub) / result|spoken help|
|listen L91|voice.py|spoken help -> listen|router.post('/listen')|book, data, request, user, db|authorize -> validate -> base64.b64decode -> Rejection -> send|{'transcript': result, 'confirmed': False}|spoken help|
|translate L111|voice.py|spoken help -> translate|router.post('/translate')|book, data, request, user, db|guard data.lang == 'mixed' or re.search('[{}=&lt;>\\\\']/\\d'? -> authorize -> re.search -> Rejection -> call -> isinstance|result / {'proposal': send(request, db, owner, book, 'translate', data, data.text, convert)}|spoken help|
|translate.convert L118|voice.py|spoken help -> convert|spoken help flow|key, t|guard not isinstance(result, str) or not result.strip() or le? -> call -> isinstance -> result.strip -> len -> result.isprintable|result|spoken help|
|playback L147|voice.py|spoken help -> playback|router.post('/speak')|book, data, request, user, db|guard data.query.external or data.query.edition != data.editi? -> authorize -> Rejection -> ask -> len -> send|{'wav': base64.b64encode(raw).decode(), 'source': data.citation}|spoken help|

---

# Problem vandha enna seyyanum?

**Safe first step** — Oru action save aachaa theriyala-na adhe data thirumba create panna mun current state refresh pannu. Credentials, cookie, local configuration illa personal exports screenshot share pannaadhe. Un database delete, downgrade, reset panna thevai illa.

|Symptom|Likely cause|First check and safe fix|
|---|---|---|
|Site open aagala|Frontend stop / address wrong|http://127.0.0.1:3000 use pannu. [README](../../README.md) Run the application section paaru|
|Checking your session / service unreachable|API or database down|http://127.0.0.1:8000/api/v1/health/ready response check. PostgreSQL, backend, frontend same setup-aa verify|
|401 / 422 / 429|Invalid login / field / limit|Email and password private-aa recheck, signup 15–256 chars, repeated attempts-na wait pannu|
|Sign out uncertain|Network interrupt|Connection restore panni Sign out thirumba. Shared computer unattended-aa vidaadhe|
|Search empty|Network, wrong ISBN, metadata incomplete|Title or author. ISBN separate. Manual entry available|
|Upload rejected|Permission, format, size, encryption|Authorized PDF, EPUB, JPEG, PNG. Max 5 MiB, 32 PDF pages / EPUB spine items, 12 MP photo. Encrypted or damaged PDF support illa|
|Queued state maarala|Worker run aagala|Same environment-la ingestion worker running-aa check. Refresh status. Cancel job queued/running-ku mattum|
|Processing failed|Extraction failure|Failed/cancelled and attempt < 3-na Retry locally. Repeated failure-na file integrity check|
|Wrong title or count|Edition mismatch|Verify extraction, correct edition-na mattum Confirm this edition. Delete file original and extracted evidence remove pannum|
|No reliable sample|Weak OCR|Review-la full transcription verify. Correction text max 1500. Paid OCR permission kudukkaadhe. OCR text tutor support guaranteed illa|
|Reader file kaanala|Photo, failed state, stale edition|PDF/EPUB and state check. File reopen. Source stamp change aana old reference historical mattum|
|Saved place and percent differ|Jump vs reading claim|Confirm padicha pages mattum. Wrong claim withdraw panni correct pannu|
|Network lost during save|Pending event|Same tab-la Retry saved event. Pending discard server write cancel illa. Full offline sync guarantee illa|
|No plan|No capacity, EPUB pace missing|Explicit sections/hour, start date, units, deadline check. Suggest daily minutes selected-na fixed daily input maarum|
|Insufficient evidence|Unsupported question, unread passage, wrong book|Correct file read and confirm, saved position check. Valid note source choose. Example page 1 “Where does water flow?”|
|Voice disabled|No consent, provider disabled, mic blocked|Type question. Transcript human verify. Mixed translation button disabled. Paid authorization bypass pannaadhe|
|Quiz illa|Interval, no reliable text, used question|Every 1, format change, continue reading. English term regex nala Tamil-only quiz gap irukku|
|No recall estimate|Rating evidence illa|Plan review → Reveal → rating. Free minutes and due date check|
|Graph blank|No eligible evidence, filter|Find concept clear, All books, All types, Refresh graph. Graph links limited rules|
|Recovery kaanala|Active gap < 7, no claims, paused, completed|Latest date and Journey state check. Demo history-a real progress maadhiri create pannaadhe|
|No final review|Remaining units or no suitable practice content|All real units confirm pannu. Supported text check. Assessment optional|
|Dashboard missing book|Current library page mattum|My books → More books / Previous books → Refresh dashboard. Export current page mattum|

## Evidence limits

- [Local testing](../STAGE_20_VALIDATION.md) Stage 20-la 239/240 backend tests executed and passed, one rollback excluded. 17 Edge checks + separate demo. Indha training-la fresh write tests repeat pannala.
- [Measurement](../FINAL_AI_EVALUATION.md) 45/50 original retrieval hits, 20/20 negative abstentions, 8 explicit relations, 40 generated choice restorations. Five misses, Tamil quiz zero. Long-term retention or expert grading validate pannala.
- [Speech](../FINAL_SARVAM_VERIFICATION.md) 3 synthetic STT samples pooled word edits 5/11, character edits 25/69. Tamil transcription meaning kooda maaralaam. Historical live response production guarantee illa.
- [Security](../FINAL_SECURITY_REPORT.md) Pillow 13.0.0 advisory historical review-la open. Direct ImageMath use kandupidikkala. Idhu fresh vulnerability audit illa. Full account erasure and automatic audit expiry complete illa.
- [Known limits](../FINAL_LIMITATIONS.md) Stage 8 reconstructed baseline original raw bytes proof illa. Shared account drop 0.31 credits full attribution illa. Last verified historical balance 1,099.69 credits current live balance-nu assume pannaadhe. Live OCR, large-scale load, continuous availability, classroom learning outcomes unverified.
- Windows setup, pinned model download, installed browser and voices depend aagum. Standalone mobile app, unsupported settings page, automatic book licensing, general-purpose free chat maadhiri features assume pannaadhe.

## Already installed local project start panna

Existing services already running-na duplicate start pannaadhe. Keela normal development instructions. Separate clean demo setup-ku [demo guide](../DEMO_GUIDE.md). Personal data change aaga koodaadhu-na screenshots-only practice choose pannu. Indha commands guide-la example mattum.

PowerShell terminal 1 — local database and API

```powershell
Set-Location C:\sarvam
powershell.exe -NoProfile -File tests/postgres.ps1 start
$env:APP_ENV="development"
$env:AKSHAR_SPENDING="disabled"
.\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --no-access-log --no-proxy-headers
```

Terminal 2 — document worker

```powershell
Set-Location C:\sarvam
$env:APP_ENV="development"
$env:AKSHAR_SPENDING="disabled"
.\.venv\Scripts\python.exe -m backend.ingestion.worker
```

Terminal 3 — already built frontend

```powershell
Set-Location C:\sarvam\frontend
.\node_modules\.bin\next.cmd start -H 127.0.0.1 -p 3000
```

AKSHAR_SPENDING OCR path-ku mattum. Other provider settings separate. Default local setup-la live configurations enable pannaadhe. Work mudinja nee start panna services-ku mattum Ctrl+C. Database nee start panni vera use illa-na root-la powershell.exe -NoProfile -File tests/postgres.ps1 stop.

---

# Judges munnadi demo eppadi nadathradhu?

## Start panna munnaadi

[Setup](../../README.md) and [demo runbook](../DEMO_GUIDE.md) follow pannu. Authorized isolated test account-la River + Lessons.pdf ready-aa vechuko. App already run aana duplicate process start pannaadhe. Existing personal history, email, export, .env screen-share pannaadhe. Demo account-la pages 1–5 confirmed, page 5 saved, usable extraction, quiz attempts unused, review time available-nu check pannu. Recovery-ku vera prepared history venum. Current account-ku gap fabricate pannaadhe.

Live demo-la answer submit, rating, confirmation ellam data save pannum. Approved demo account-la mattum seyyanum. Training read-only-na keezha irukkura screenshots use pannu. Recording-la 10-day gap, sample account, replay speech ellam disclose pannu. Model assets installed irundha local Q&A-ku internet thevai illa.

## 3-minute pitch

|Time|Screen and action|Enna sollanum|Prerequisite / fallback|
|---|---|---|---|
|0:00–0:25|My books → Why read this book? → goal “Understand water” → Generate motivation|“Oru reader-ku start panna oru reason-um, thirumba vara oru place-um venum.” Goal-specific local prompt kaattu|Saved book, screen 01|
|0:25–0:55|Reading & progress → Read Lessons.pdf → page 5 coverage kaattu|“Open panna page-um padichen-nu confirm panna page-um separate.” Position and evidence distinction|5 claims, screen 02|
|0:55–1:35|Ask about this book → Where does water flow? → Ask question → Open citation|“East-nu answer kidaichaa, original page-la check pannalaam.” Source traceability|Native page 1, screen 04. Citation jump apram page 5-ku thirumba po|
|1:35–1:55|What is the capital of France? → Ask question|“Book evidence illana answer guess pannaama stop pannum.”|Same file, screen 05|
|1:55–2:30|Reading checkpoint → Every 5 → Submit answer → Understanding and gaps|“Thappu answer next practice-ku signal.” Prompt-ku porundhura example use pannu|Unused question, screens 06–07|
|2:30–3:00|Recall practice → 2 → Plan review. Reading dashboard → Refresh dashboard|“Idhu reader-ku eppo revisit pannalaam-nu estimate kudukkum. Actual learning gain study innum thevai.”|Reviewable concept, screens 08,14|

## 10-minute technical demo

|Time|Click, input, output|Judge-kku solla vendiyadhu|Fallback|
|---|---|---|---|
|0–1 min|Your account → Open my library. Manual entry → title, edition, pages fields kaattu. Prepared River select pannu|“Metadata and content separate. User authorized file mattum attach pannuvom.”|Sample Library screenshot|
|1–2|Attach or verify files → Verify extraction. Why read this book? → Science → Generate motivation|“Page evidence, quality flags and genre policy traceable.”|Extraction slow-na existing processed file, screen 01|
|2–3|Reading planner → saved book, 12 units/hour, 20 min → Preview plan|“Capacity and deadlines check pannuvom. Confirm panna munnaadi version save aagaadhu.”|Valid calendar illa-na chapter 07 calculation kaattu|
|3–4|Reading & progress → Read Lessons.pdf → Personal note → Save note. Record physical reading form mattum kaattu|“Progress intervals overlap aana unique coverage count pannuvom.”|Screens 02–03|
|4–5|Water question, France question. Reply language options kaattu|“MiniLM meaning, BM25 word match, source boundary. Speech optional, indha demo-la paid request illa.”|Screens 04–05|
|5–6|Checkpoint → Short answer → answer → feedback. Understanding and gaps|“Scored attempts mattum gap signal. Skip unscored.”|Screens 06–07|
|6–7|Recall practice → Plan review → Reveal term → honest rating|“FSRS review history vachu next due time estimate pannum.”|Empty queue-na screen 08|
|7–8|Personal knowledge graph → Find concept water → node and Evidence references|“Graph link source evidence-oda varum. Same word different book-na automatic merge illa.”|Screen 09|
|8–9|Prepared inactive example-la recovery panel → Resume saved position. Suggest next action|“7+ days active journey gap irundha return offer. Reader control-la dhaan action.”|Screens 10–11. Indha account-ku gap illana recording-nu sollu|
|9–10|Prepared completed journey-la Practice and teach-back → Start optional final review → answer, reason → Confirm and assess. Dashboard refresh|“Recall match and application structure separate. Prepared set-la retrieval 45/50. Tamil and long-term validation limitations irukku.”|Screens 12–15|

## Demo fail aana

- Server unavailable-na [video](../../demo/BIBLION.mp4) open pannu. 194 seconds, 3-minute slot-kku full play panna neram pathaadhu. Citation and return portions choose pannu.
- [Slides](../../demo/BIBLION.pdf) or [screenshots](09_COMPLETE_PRACTICAL_WALKTHROUGH.md) local-aa open pannu. Idhu edited, narrated app captures. Continuous live video-nu sollaadhe.
- External service down-na typed question use pannu. Replay-na “munnaadi recorded sample” nu sollu. Failure-a success maadhiri present pannaadhe.
- Closing line — “BIBLION-la answer kidaikkaradhu first step. Adha endha passage support pannudhu, enna revise pannanum, enga resume pannanum-nu reader paakkalaam.”

---

# Viva practice — 58 questions

Mudhala answer paakkaama solli paaru. Apram answer and source compare pannu. Beginner section-la product flow, intermediate-la processing, advanced-la design trade-offs explain pannu.

## Beginner

### 1. BIBLION enna problem solve pannudhu?

Padicha idam, doubt, missed concept, next review ellam oru book-oda connect pannum. [Evidence — dashboard](../../backend/dashboard.py)

### 2. Normal PDF chatbot-lendhu difference?

Print pages, shared plan, recovery, quiz, recall, application evidence-um irukku. [Evidence — reading/api](../../backend/reading/api.py)

### 3. Website-la ethana routes?

Root, login, register, account, library. Dashboard library panel. [Evidence — page](../../frontend/app/page.tsx)

### 4. Root yen account-ku pogudhu?

Session irundha unnecessary login avoid pannalaam. Illana login redirect. [Evidence — account/page](../../frontend/app/account/page.tsx)

### 5. Register panna automatic login aagumaa?

Illa. 202 request received apram credentials use panni Sign in pannanum. [Evidence — credentials](../../frontend/app/credentials.tsx)

### 6. Display name edhukku?

Your account-la yaar login pannirukkaanga-nu reader verify pannalaam. [Evidence — account/page](../../frontend/app/account/page.tsx)

### 7. Password database-la eppadi store aagum?

Argon2id hash. Login time-la verify pannum. [Evidence — security](../../backend/security.py)

### 8. Authentication vs authorization?

Login yaaru-nu check. Andha book unnudhaa-nu check pannradhu authorization. [Evidence — identity](../../backend/identity.py)

### 9. ISBN irundha PDF varumaa?

Illa. Edition identify panna use aagum. File rights separate. [Evidence — catalog/domain](../../backend/catalog/domain.py)

### 10. Search-ku internet venumaa?

Live Open Library lookup-ku venum. Manual entry-ku local services podhum. [Evidence — catalog/providers](../../backend/catalog/providers.py)

### 11. Manual entry-la required enna?

Title. Theriyadha metadata blank vidalaam. [Evidence — library/page](../../frontend/app/library/page.tsx)

### 12. Goal edhukku?

Same book-ku exam preparation and leisure reading task different-aa irukkalaam. [Evidence — insights/core](../../backend/insights/core.py)

### 13. Genre override yen?

Ambiguous metadata reader-kku correct panna chance venum. [Evidence — insights/core](../../backend/insights/core.py)

### 14. Upload 202-na ready-aa?

Queue accepted. Worker processing and verification mudiyanum. [Evidence — ingestion/api](../../backend/ingestion/api.py)

### 15. OCR enna?

Image-la irukkura letters text-a extract pannura process. Mistakes possible. [Evidence — ingestion/extract](../../backend/ingestion/extract.py)

### 16. PDF mark vs EPUB highlight?

PDF page anchor. EPUB selectable passage quote anchor. [Evidence — library/reading](../../frontend/app/library/reading.tsx)

### 17. Next click pannina page read-aa?

Position move aagum. Confirm page read thani claim. [Evidence — reading/api](../../backend/reading/api.py)

### 18. Timer end pannina quiz kandippa varumaa?

Illa. Eligible confirmed content and interval venum. [Evidence — quiz](../../backend/quiz.py)

### 19. Notes search eppadi?

UI lowercase query body, topic, quote, chapter, kind-la match pannum. [Evidence — library/reading](../../frontend/app/library/reading.tsx)

### 20. Dashboard refresh yen?

Adhu already fetch panna snapshot. Changes kaatta fresh summary venum. [Evidence — library/dashboard](../../frontend/app/library/dashboard.tsx)

## Intermediate

### 21. Print range overlap eppadi?

1–3 and 2–5 merge pannina 5 unique pages. [Evidence — reading/domain](../../backend/reading/domain.py)

### 22. PDF print numbering same-aa?

Assume panna koodaadhu. Reader verify panna mapping irundha physical coverage-la use pannum. [Evidence — reading/domain](../../backend/reading/domain.py)

### 23. Plan time eppadi?

12 units/hour-na unit-ku 300 seconds plus applicable support time. [Evidence — planner/domain](../../backend/planner/domain.py)

### 24. Deadline impossible-na?

Capacity checks issue identify pannum. More time illa less workload try pannu. [Evidence — planner/engine](../../backend/planner/engine.py)

### 25. Preview and confirm yen separate?

Proposed schedule compare pannitu valid signature, expiry and state check apram save panna. [Evidence — planner/api](../../backend/planner/api.py)

### 26. BM25 edhukku?

Rare exact terms relevant passage-a rank panna help pannum. [Evidence — retrieval](../../backend/retrieval.py)

### 27. Embedding enna?

Sentence meaning-a numbers vector-aa represent pannum. Similar vectors compare pannalaam. [Evidence — retrieval](../../backend/retrieval.py)

### 28. Rank fusion yen?

Word score and vector score scales different. Ranks combine panna direct scale dependency kuraiyum. [Evidence — retrieval](../../backend/retrieval.py)

### 29. RAG inga enna?

First permitted evidence retrieve pannum. Apram selected text vachu response build pannum. [Evidence — tutor](../../backend/tutor.py)

### 30. Hallucination eppadi reduce pannuveenga?

Source scope, support checks, exact sentence match, insufficient evidence response. Zero risk guarantee illa. [Evidence — tutor](../../backend/tutor.py)

### 31. Spoiler boundary eppadi?

Story policy-la first unconfirmed unit-kku munnaadi mattum. Saved position additional cap. [Evidence — tutor](../../backend/tutor.py)

### 32. Tamil question support irukkaa?

UI Tamil reply and local retrieval support irukku. Ella passage translation guarantee illa. [Evidence — library/reading](../../frontend/app/library/reading.tsx)

### 33. Voice paid-aa?

External speech-ku permission and budget venum. Draft recording and text entry separate. [Evidence — voice](../../backend/voice.py)

### 34. Quiz difficulty eppadi maarum?

Last wrong supported. Last two correct challenge. Mathadhu standard. [Evidence — quiz](../../backend/quiz.py)

### 35. Skip wrong answer-aa?

Illa. correct null, score inference illa. [Evidence — quiz](../../backend/quiz.py)

### 36. Descriptive-ku mark eppadi?

Rubric and needs review. Exact numeric grade illa. [Evidence — quiz](../../backend/quiz.py)

### 37. Last three True False True status?

Recent 2/3. Mixed-na inconsistent. Sample uncertainty irukku. [Evidence — learning](../../backend/learning.py)

### 38. Recall estimate and marks same-aa?

Illa. FSRS review rating and time vachu estimate. Quiz marks observed answers. [Evidence — memory](../../backend/memory.py)

### 39. Five minutes-la ethana cards?

Capacity irundha maximum 2. Oru card-ku 2 minutes budget. [Evidence — memory](../../backend/memory.py)

### 40. Rating undo eppadi?

Latest applicable event reverse panni surviving history replay pannum. [Evidence — memory](../../backend/memory.py)

## Advanced

### 41. Dependency cycle eppadi avoid pannuveenga?

Requires edge serkkum mun opposite path already irukkaa check pannum. [Evidence — graph](../../backend/graph.py)

### 42. Same term different book-na?

Definitions mismatch-na compare definitions. Alias match-na possible synonym. Auto merge illa. [Evidence — graph](../../backend/graph.py)

### 43. Recovery threshold?

Active incomplete journey, previous claim date-la irundhu 7 days illa adhigam. [Evidence — recovery](../../backend/recovery.py)

### 44. Application rubric eppadi?

Term + action + reason link, uncertainty words, unique words count check pannum. [Evidence — practice](../../backend/practice.py)

### 45. Programming answer execute pannumaa?

Illa. Explanation structure mattum evaluate pannum. [Evidence — practice](../../backend/practice.py)

### 46. Agent autonomy evlo?

Permission-based dispatch. Recovery, review, quiz, reading suggest pannum. Arbitrary code execution illa. [Evidence — gateway](../../backend/gateway.py)

### 47. Double submit vandha?

Supported event paths-la same request identity replay check pannum. New ID use panna separate action aagalaam. [Evidence — reading/api](../../backend/reading/api.py)

### 48. LLM-ku ella work-um yen kudukkala?

Exact progress and grading rules predictable, audit panna easy, network dependency kuraiyum. [Evidence — quiz](../../backend/quiz.py)

### 49. Provider output epdi validate pannuveenga?

Strict schema, allowed genre/source or exact passage match. Unexpected output reject. [Evidence — insights/provider](../../backend/insights/provider.py)

### 50. API timeout-na free-aa?

Assume panna koodaadhu. Unresolved reservation reconcile aagura varaikkum duplicate avoid pannu. [Evidence — ingestion/akshar](../../backend/ingestion/akshar.py)

### 51. OCR low confidence eppo?

Block score 0.83-kku keezha illa score missing-na warning. Overall accuracy score illa. [Evidence — ingestion/quality](../../backend/ingestion/quality.py)

### 52. Retrieval accuracy evlo?

Prepared corpus 45/50 expected hits. 45/45 returned provenance. General benchmark illa. [Evidence — FINAL_AI_EVALUATION](../FINAL_AI_EVALUATION.md)

### 53. Tamil quiz yen fail aagudhu?

Candidate regex English A–Z letters at least three length edukkum. Tamil-only terms qualify aagaadhu. [Evidence — quiz](../../backend/quiz.py)

### 54. Live Sarvam test enna prove pannudhu?

Rendu isolated chat cases success. Full integrated voice and tutor production certification illa. [Evidence — FINAL_SARVAM_VERIFICATION](../FINAL_SARVAM_VERIFICATION.md)

### 55. Load test evlo?

Clean ten-reader cohort 30 requests, median 429 ms, p95 462.9 ms. Single host short run. [Evidence — FINAL_ROBUSTNESS_REPORT](../FINAL_ROBUSTNESS_REPORT.md)

### 56. Rollback tested-aa?

Final run-la destructive migration cycle exclude panninaanga. Forward checks rollback proof illa. [Evidence — FINAL_SECURITY_REPORT](../FINAL_SECURITY_REPORT.md)

### 57. Why not claim production ready?

Short local load, open dependency risk, privacy lifecycle and limited language tests irukku. [Evidence — FINAL_LIMITATIONS](../FINAL_LIMITATIONS.md)

### 58. Learning improve aagudhaa?

Adha establish panna delayed recall controlled study venum. Current results software evidence mattum. [Evidence — FINAL_JUDGE_REVIEW](../FINAL_JUDGE_REVIEW.md)
