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
