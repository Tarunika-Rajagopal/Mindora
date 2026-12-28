# Graph evaluation

Run python -m pytest tests/test_graph.py -q. Generate Lessons.pdf with python -m tests.test_quiz and run node graph-check.mjs from frontend against the local test API, worker and production Next server. Results use development fixtures. The initial longest-word approach included relation verbs. After reviewing the same fixture, subject rules were added and some unassessed verbs excluded. These are regression measurements with no independent holdout.

| Check | Observed |
|---|---|
| Confirmed pages 1–5 | Six expected terms and six extracted. Water 1, plants and sunlight 2, gravity 3, roots 4, leaves 5. All six first-source units agreed. |
| Single book | Exactly one requires edge from roots to water. Repeat response equal. Two annotation references and the active review ID and due date present. |
| Two books with identical fixture | 12 distinct nodes, eight distinct edges including six of six expected terminology links. Zero extra edges. No claims about unrelated corpora. |
| Negative examples | Missing endpoint, unsupported wording, stale stamp, duplicate and cycle all rejected. Zero unsupported links accepted in these probes. |
| Resolution | Five of five expected decisions for capitalization, Tamil alias, car synonym, conflicting bank definitions and car versus cart. |
| Traversal | Both expected descendants returned for a two-hop path. |
| Privacy | Foreign request 404, zero graph records delivered. Undo removed the first book’s six nodes on refresh. Ravi hidden at five pages and visible at seven with meets. |
| Edge browser | 248 ms from opening to first visible node, one successful 390 × 844 run. Search, gap, quiz evidence, relation filter, source and navigation passed. |

No live or simulated Sarvam extraction. No estimate of real-world accuracy or tail latency.
