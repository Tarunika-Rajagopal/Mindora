# Retrieval and answer evaluation

Run python -m tests.setup_minilm then python -m tests.evaluate_tutor and python -m pytest -q tests/test_tutor.py. Fixtures are authored locally. Each query has one designated relevant sentence among eight, including a Tamil query and sentence. The water example and other development prompts informed thresholds. No untouched benchmark or general language guarantee.

| Ranking | Recall@3 | Precision@3 | MRR |
|---|---:|---:|---:|
| BM25 | 1 | 0.3333 | 1 |
| Quantized MiniLM | 1 | 0.3333 | 0.9375 |
| Reciprocal rank fusion | 1 | 0.3333 | 1 |

Precision uses three slots and one relevant item. Semantic retrieval put the expected water line second. No hybrid gain over lexical demonstrated here. Final gated search returned the gold passage first on 8/8 and abstained on two absent topics and a malicious instruction. Four additional development near misses about price, color, number and cause failed before attribute checks and passed after. Two accounts, another book, withdrawn claims, invalidated sources and a later-page train answer tested through the API. No observed cross-owner or wrong-book result. No production incidence estimate.

Reviewed cases include Water flows east with direction preserved in English and Tamil frames and a map example labelled illustrative. The train arrival sentence cannot justify a fare. Provider fixtures accepted the one matching ID and sentence, rejected both forged variants, preserved uncertainty and safely handled malformed and timed-out responses. These cases establish exact evidence matching within the sample only. Live generation latency, quality, rate limits for this account and billable usage were not measured.

Eight ranking calls including cold startup took 2227 ms with a 390 MiB process RSS increase on CPU. Warm answerable retrieval took 46.53–60.99 ms and local explanation formatting 0.015–0.29 ms. GPU unused. A repeated 50-sentence block gave 9, 5 and 4 windows for width/overlap 48/0, 96/12 and 120/24. Selected 96/12 for bounded overlap below the model input limit. Disabling tokenizer-level truncation fixed missing tails. test_offsets guards the last words. No external tokens purchased.
