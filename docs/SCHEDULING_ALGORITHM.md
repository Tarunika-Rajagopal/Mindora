# EDF-1 | Ordered integer allocation

For each active book i, remaining units R equal extent minus offset. At p units per hour, reading seconds per unit are ceil(3600/p). Add separate assessment and revision seconds to get cost c. This conservatively rounds each unit before summing. Example at 31 units/hour the cost before support is 117 seconds. Per-day averages use ceil(total seconds / (60 × eligible dates)). Averages alone cannot authorize a plan.

Allocate nonnegative integers x(i,d) with sum over d equal to R, x zero outside the authorized window, and sum over i of c(i) × x(i,d) at most 60 × available minutes on d. Hard constraints include identity, all active commitments, availability, date bounds, ordered ranges and workload. Soft preferences are deadline-first ordering, higher priority on deadline ties, then stable UUID ordering and reduced peak load.

1. Check individual integer capacity and release/deadline interval bounds.
2. Traverse days in order. Pack whole units by earliest deadline, descending priority, then ascending UUID. Unused fragments can fit another book. A final partial batch is allowed, never a fraction of a unit.
3. If greedy packing fails for at most 18 remaining units and 14 dates, enumerate nondecreasing day assignments within each book with a 5,000-node expansion bound. Only a fully exhausted tree proves failure. Larger or interrupted searches can be unresolved.
4. With explicit targets attempt smaller daily peaks by bounded bisection in whole minutes. Keep a feasible witness at every successful step. Greedy packing is not monotone in general, so this is a balancing heuristic without an optimality claim. Open-ended work uses the forward schedule.
5. The independent validator checks IDs, settings, dates, capacities, exact component times, source provenance, sequence, range coverage and no duplicates. Only the validated complete result is signable.

For B books, D days and maximum M minutes, sorting costs O(B log B), interval checks O(B²(B+D)), packing O(BD log M) with balancing and O(BD) storage. Optional search is exponential before bounding, with at most 5,000 expanded nodes and 14 candidate dates per node. Trying one pause per book adds O(B²D). The bound and small evaluation favored standard Python over a new solver dependency.

[Feasibility](FEASIBILITY_ENGINE.md) · [Evaluation](READING_PLANNER_EVALUATION.md)
