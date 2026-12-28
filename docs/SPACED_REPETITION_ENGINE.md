# Scheduler

Pinned fsrs==6.3.5. See [Py-FSRS reference](https://github.com/open-spaced-repetition/py-fsrs). The Python integration uses Scheduler with enable_fuzzing=False, desired retention 0.9, initial learning steps 60 and 600 seconds, relearning step 600 seconds and maximum interval 36500 days. The full parameter vector is recorded with each event. All review instants are timezone-aware UTC. Use Again for forgotten, Hard for successful but difficult recall, Good for ordinary recall and Easy for effortless recall. Partial or uncertain responses have no automatic mapping. The reader decides whether to rate.

Estimated retrievability is computed at request time by the pinned implementation. No artificial review occurs when a due date passes. Overdue cards remain eligible until another explicit rating. Card IDs are deterministic for replay, using a stable digest prefix. No automatic quiz-score conversion.
