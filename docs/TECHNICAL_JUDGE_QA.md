# Judge interview notes

Module references point to FINAL_MODULES.md and its associated test evidence.

### 1. Why build BIBLION?

A reader returning after a gap needs a credible place to resume. The demo connects saved progress to a recovery choice. DEMO_GUIDE.md

### 2. What would a PDF question box miss?

A physical session, a joint schedule and a later recall decision all depend on durable reader state. M02, M03, M10, M14

### 3. Why hybrid processing?

Local evidence boundaries remain enforceable when a remote language service is unavailable. M07, M08

### 4. Which decisions stay deterministic?

Progress union, authorization and gateway spending decisions must be reproducible. M10, M20

### 5. Why Sarvam?

The integration targets Tamil, English and mixed speech. The samples establish feasibility with errors, without a vendor ranking. FINAL_SARVAM_VERIFICATION.md

### 6. Where is the LLM used?

Two isolated chat requests tested structured output. The local tutor demonstrates extractive evidence without a live LLM dependency. FINAL_API_EXPENDITURE.md

### 7. What did those calls prove?

One answer identified Willow Pier and E1. The other returned null. Two examples cannot establish general accuracy. FINAL_SARVAM_VERIFICATION.md

### 8. How does retrieval work?

Local MiniLM representations support matching within permitted content. Inspect the retrieved source before interpreting the answer. M07

### 9. What makes a citation checkable?

Compare the returned text and location with the authorized source unit. All 45 returned probes preserved provenance. FINAL_AI_EVALUATION.md

### 10. How do you reduce hallucinations?

Keep output tied to source spans and refuse evidence gaps. An authentic span can still be irrelevant. M07

### 11. How are spoilers bounded?

Restrict narrative evidence to the continuous completed prefix, even if a reader jumps ahead. M13

### 12. What happens to overlapping progress?

Confirmed coverage uses interval union so duplicate physical and digital ranges contribute once. M10

### 13. Can a print reader participate?

Create metadata manually and confirm progress. Without text the tutor lacks quotable evidence. M04, M10

### 14. How does a plan change?

Shared capacity constrains allocation. Confirm revised choices when availability changes. M02, M03

### 15. What if genre is wrong?

The reader can override the suggestion. Sparse descriptions can leave genre unknown. M05

### 16. How is motivation grounded?

Templates use supplied book context and goals. Encouragement is original rather than an attributed quote. M01

### 17. How are notes connected?

Saved anchors link a note to reading context. PDF anchors have page granularity. M06, M09

### 18. What makes quizzes adaptive?

Checkpoint state and previous learning evidence guide follow-up. Inspect the source for the missing word. M11, M12

### 19. What did quiz testing measure?

Forty choice items restored the source word. Tamil produced zero items. This measures reconstruction only. FINAL_AI_EVALUATION.md

### 20. Does skipping mean failure?

A skipped checkpoint supplies no observed wrong answer. Compare the skip and attempt paths. M11

### 21. How do you identify a gap?

Use recorded responses and linked evidence to target reassessment. Sparse attempts limit confidence. M12

### 22. How is retention estimated?

FSRS derives scheduling state from review events. Replay checks consistency, without measuring human memory. M14

### 23. When should a reader review?

Use the computed due date and record the next outcome. The estimate changes with review history. M14

### 24. How are graph edges built?

Extract explicit supported relations and retain source provenance. Eight expected relations appeared in the small corpus. M16

### 25. Can names be merged safely?

Shared spelling alone does not prove shared identity. Inspect the book and source before inferring connections. M16

### 26. How does recovery work?

After seven days of inactivity offer an optional return using previous progress. The demo seeds ten days. M15

### 27. How is application assessed?

Scenario prompts and rubric checks compare a response with expected concepts. A human must judge nuanced transfer. M17

### 28. Can submitted code execute?

Coding practice treats submitted text as evidence for review. No execution sandbox is offered. M17

### 29. Is oral scoring automatic?

Teach-back uses a confirmed self-transcript. Delivery and pronunciation remain outside the rubric. M18

### 30. Must the reader take a final test?

Completion can proceed without the optional assessment. Missing assessment evidence remains unknown. M18

### 31. What is autonomous here?

State triggers bounded recommendations. Gateway checks constrain actions and replay. Reader decisions remain explicit. M20

### 32. How is cost controlled?

Keep spending disabled locally, enforce budget checks and separately authorize live probes. The verification allowance is closed. M20

### 33. What is the actual bill?

Usage was 141 input and 26 output tokens. An itemized debit requires later account evidence. FINAL_API_EXPENDITURE.md

### 34. How do provider failures appear?

Reject malformed output and retain local text paths. Replay exercises failure handling without charging the reader. M08, M20

### 35. What protects private files?

Validate uploads and enforce owner scope. Keep private runtime storage outside distribution. FINAL_SECURITY_REPORT.md

### 36. How do you test two users?

Exercise cross-account access denial and owner-scoped export. This covers tested routes only. M19, FINAL_SECURITY_REPORT.md

### 37. Can the reader erase everything?

Annotation deletion is scoped. Full account erasure and audit expiry remain open. FINAL_LIMITATIONS.md

### 38. How accurate is Tamil speech?

The synthetic Tamil sample had three word edits in three reference words. Require correction and confirmation. FINAL_SARVAM_VERIFICATION.md

### 39. What does 90 percent mean?

45 of 50 prepared prompts returned the expected unit. Five misses matter even though all returned citations matched. FINAL_AI_EVALUATION.md

### 40. How representative is the load test?

Ten simulated readers on one machine expose queueing. Distributed sustained traffic remains untested. FINAL_PERFORMANCE_REPORT.md

### 41. Which dependency needs attention?

Pillow 13.0.0 has an open advisory. No direct ImageMath use was found. Track remediation. FINAL_SECURITY_REPORT.md

### 42. How can judges reproduce this?

Use the archive checksums, clean setup and synthetic fixtures, then repeat the browser walkthrough. REPRODUCIBILITY_REPORT.md

### 43. What experiment comes next?

Predefine delayed recall measures, recruit consenting bilingual readers, compare against a baseline and blind the scoring. No such trial has run. FINAL_LIMITATIONS.md
