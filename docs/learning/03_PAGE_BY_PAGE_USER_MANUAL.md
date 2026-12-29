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
