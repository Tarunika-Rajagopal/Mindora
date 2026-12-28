# State and replay

Each term is local to an owner, book, edition, document stamp and selected source reference. Review events record server UTC, model, scheduler parameters, prior and next card state, request data, source hash and quiz IDs. A withdrawn latest rating remains auditable but is removed during replay. Recompute the state deterministically from surviving events, preserving failure count, last Good or Easy rating, review count, next due time and latest event identifier. A version change needs explicit migration before replay under another algorithm.

A cold card has no interval, due time or estimate. Merely reading or passing a quiz does not create a rating. Corrections to visible assessment evidence are reflected when current priority is rebuilt. Changed source anchors may hide earlier evidence until the source becomes eligible again.
