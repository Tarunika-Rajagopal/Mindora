# Reading evidence evaluation

See FINAL_PROTOCOL.md. Run python -m tests.evaluate_final with local model files. SHA-256 of the frozen UTF-8 corpus is c565b11c5daaa8bb63cac2e89b31a5c45d06acb2ab55247a4a72c9d0223d79a7. Original short lessons and narrative sentences written for evaluation. No independent expert annotations. Each positive has one predefined target and answer substring. Negative probes repeated by document. English-heavy lexical overlap and dependent examples preclude generalization.

| Document | First correct / 10 | Omitted unit IDs | Restored choice questions / 10 |
|---|---:|---|---:|
| The north pier |9|8|10|
| An orchard notebook |9|5|10|
| Reliable queues |9|4|10|
| Small habits |8|3, 5|10|
| தமிழ் இயற்கை |10|none|0|

Precision at one 45/45 returned first hits. Recall 45/50. Top citation text matched its claimed unit 45/45. No unsupported first passage among 45 returned. This measures the retriever, not unrestricted generated prose. Negative abstention 20/20, including ambiguous Why and future-event wording. The reminder timing and Sunday review questions were missed. Multiple-choice keys restored case-folded text with unique options on 40/40 generated items. Tamil generation coverage 0/10. Semantic distractor quality and educational difficulty not independently rated.

Explicit label mapping 5/5, not independent genre inference. See test_insights for conflict, missing context and local suggestions. Four named pairs and four explicit dependencies matched the protocol's eight links with no extras in the candidate projection. Eight of eight dependency endpoint terms found. Whole-entity precision not evaluated because no exhaustive inventory exists. Words like “between” were proposed as concepts. See test_graph for cross-book association, duplicate and owner checks. Synthetic matches are not general semantic resolution.

The independent legacy literature rerun via python -m tests.evaluate_stage19 returned four of four and abstained twice. test_learning, test_recovery and test_practice cover bounded fiction, position and transparent scoring categories. test_memory checks replay and scheduling. No evidence for long-term learning improvement. The actual concept review history and quiz answers remain distinct from model estimates. See FINAL_SARVAM_VERIFICATION.md for live and historical language results.
