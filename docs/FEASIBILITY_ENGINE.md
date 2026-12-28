# Stage 6 | Feasibility decisions

The individual unit_window check sums floor(daily seconds / unit cost) inside each book window. The deadline_window check compares the jobs wholly constrained to each release/deadline interval against all seconds in that interval. This includes deadline prefixes. These are necessary conditions. Passing them does not prove that differently sized units pack.

- feasible means an independently checked schedule exists.
- suggestion uses tentative capacity and must be resubmitted with authorized minutes.
- insufficient indicates missing extent, mapping or pace. Invalid fields instead return 422.
- infeasible requires a violated necessary condition or exhaustive small packing failure.
- unresolved means no validated witness or proof. No confirmation is issued.

Recommendations are separate witness searches. Try adding whole minutes on available dates only, bounded by 1,440 per date. Try a common extended deadline, preserving releases and exceptions. Try pausing one book while retaining all others. Only independently checked adjustments are offered as fits. The proposed extension is a witness date, not a global minimum. If none is found, request revised availability. Priority cannot remove a time deficit. No alternative alters saved constraints.

Example from test_deadlines. Four one-minute units, Monday excluded and Tuesday three minutes, give a 60-second shortfall. Add one minute on Tuesday or allow Thursday March 2, 2028 with Wednesday unavailable. The rejected plan stays unconfirmed.

See [algorithm](SCHEDULING_ALGORITHM.md) and [validation](STAGE_06_VALIDATION.md).
