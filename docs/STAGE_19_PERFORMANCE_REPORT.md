# Controlled local measurements
Windows, AMD Ryzen 5 7235HS, 8 logical processors, 25,439,199,232 bytes physical RAM. Python 3.13.3, PostgreSQL 18, CPU ONNX MiniLM. Use python -m tests.evaluate_stage19. The timing run used the in-process ASGI client, local worker and two independent accounts. Other machine activity including a frontend build was not isolated. Total harness wall time 11.77 s including retrieval quality. Peak sampled main-process RSS 609.2 MiB and CPU 226.7% where 100% is one logical core. Sampling every 100 ms excludes child processes and database.

| PDF pages | Bytes | Upload through extraction and reader metadata, ms |
|---|---|---|
|2|1322|1438|
|12|5316|1234|
|32|13321|1180|

One observation each. Startup likely contributes. These PDFs use short repeated synthetic text, without OCR. The largest represents the current page ceiling only.

| Operation | Samples | Median ms | Nearest-rank p95 ms | Maximum ms |
|---|---:|---:|---:|---:|
| Retrieval and response |12|104.21|228.99|228.99|
| Graph generation |12|36.56|58.65|58.65|
| Single-book dashboard |12|42.84|59.00|59.00|
| Parameterized count on reading_events |30|0.71|1.68|1.94|
| Recommendations, paired users |20|87.05|96.27|292.32|

Four API samples per size per operation plus ten pairs of concurrent recommendations at 18.19 requests/s. Zero failed requests in these 56 timed API samples. One graph, dashboard and retrieval sweep per repetition. Retrieval had the highest median, with model setup and per-request indexing costs. Tails on twelve samples are the sample maximum. No throughput SLA, production-scale validation or independent sustained load test.