# Hybrid retrieval

backend/retrieval.py tokenizes Latin and Tamil text and removes common English question words. BM25 uses k1 1.2 and b 0.75. Dense scores are cosine similarities in the normalized 384-dimensional space. Stable reciprocal rank fusion adds 1/(60 + one-based rank) for each positive ranking. Corpus order breaks ties. An explicit request to explain a chosen entry can bypass similarity gating within that entry alone. Otherwise require at least 0.51 semantic similarity and lexical overlap below 0.58. These are development heuristics without probability calibration.

Use the same authorized corpus for all paths. Rank at most 96 chunks and select up to three containing eligible sentences. Return one supported citation. An empty set leads to abstention. A model integrity error does not trigger any external fallback. New requests re-derive scope from the database. A request-scoped index avoids stale cross-account or mixed-model vectors at the cost of repeated CPU work.
