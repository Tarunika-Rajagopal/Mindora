# Stage 6 | Controlled local evaluation

Run python -m tests.evaluate_planner and python -m pytest -q tests/test_planner.py from the repository environment. All fixtures are synthetic. No external service, solver or human compliance data.

## Independent oracle

[Evaluator](../tests/evaluate_planner.py) enumerates 1,800 two-book cases. Each book has one or two units costing one, two or three minutes. Each day has zero through four minutes. Book one is due on day one or two, book two on day two. An independent loop tries every pair of first-day counts and computes the remainder directly. It does not use the planner to label cases. For accepted plans it reconstructs the set of individual unit identities and charges minutes independently.

| Measure | Final run |
|---|---:|
| Independently feasible and scheduled | 491/491 |
| Independently impossible and detected | 1309/1309 |
| False infeasibility, false feasibility, unresolved | 0 each |
| Repeated equal results | 1800/1800 |
| Feasible cases with full unit conservation, integer ranges and deadlines | 491/491 |
| Duplicate units, shared-day overloads, deadline violations | 0 each |
| Allocation rows | 1088 |
| Additional same-day book groups | 170 |
| Median and maximum engine time | 0.9846 and 3.427 ms |
| Eight books × 366 days, 2000 units | 339 slots in 13.403 ms |

The initial greedy run left 16 feasible and 33 infeasible instances unresolved. A bounded ordered search resolved all 49. Example with a one-minute book and a two-minute book due day two, available minutes 2 then 1. Greedy can spend one minute on the first book on day one and strand the second. The valid assignment reverses that order. Larger cases may remain unresolved. These timings exclude HTTP, database, report resolution and rendering. They provide no guarantee about optimality or production throughput.

## Other controlled cases

| Requested cases | Fixture and expected result |
|---|---|
| 1–3, 7–8 | test_deadlines checks four 1-minute units in two days. 2+2 and 1+3 fit. Excluding day one leaves a deficit of 60 seconds |
| 4–6 | test_api and Edge request missing extent. Invalid pace rejected by test_invalid_goal. Offset equal to extent schedules zero |
| 9–10, 17 | test_pace contrasts Fiction and Technical, checks sample precedence and 31/hour rounds to 117 seconds |
| 11–16 | Oracle and test_packing cover common and different deadlines, priority tie-breaking, prefix failure with sufficient total time and a greedy miss. test_api rejects omitted commitments |
| 18–21 | Edge adds Ash, rejects 1 minute/day and accepts 20. test_api changes duration and priority. test_pace changes rate |
| 22–23 | test_missed preserves four outstanding units with only two minutes left. Unconfirmed baseline rejected |
| 24–25 | test_api concurrent confirmation yields one save and one conflict, foreign reads and writes denied |
| 26–28 | test_sources checks synthetic EPUB manifest and PDF anchors, partial upper boundary, invalid maps and conflicting catalog extent |

The Edge account has two successful confirmations. Version 1 allocated 152 seconds each of seven days. Version 2 allocated 650 seconds per day across two titles with 550 seconds spare. Daily load range was zero and the last allocation fell on the deadline. The API lifecycle test preserved the first version through five revisions. No adherence prediction or population-level preference measurement.

[Validation and command record](STAGE_06_VALIDATION.md)
