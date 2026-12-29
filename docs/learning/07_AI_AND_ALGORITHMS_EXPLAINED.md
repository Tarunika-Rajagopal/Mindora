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
