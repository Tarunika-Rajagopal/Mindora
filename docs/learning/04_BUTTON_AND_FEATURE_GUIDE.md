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