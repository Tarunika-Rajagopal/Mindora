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
