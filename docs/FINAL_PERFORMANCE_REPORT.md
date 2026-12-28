# Local benchmark

Windows, Ryzen 5 7235HS, 8 logical processors, 25.4 GB RAM, Python 3.13.3, PostgreSQL 18, CPU MiniLM. Local ASGI in-process requests exclude internet and browser latency. Run python -m tests.evaluate_stage19 without the background worker. The 13.25 s run sampled 610.7 MiB process RSS peak and 240.9% CPU peak (100% per logical core). Child processes and PostgreSQL are excluded. No HTTP errors in 56 timed API requests.

| Operation | n | Stage 19 median ms | Current median ms | p95 ms | max ms |
|---|---:|---:|---:|---:|---:|
|Retrieval|12|104.21|135.24|295.94|295.94|
|Graph|12|36.56|34.42|62.79|62.79|
|Dashboard|12|42.84|44.63|56.21|56.21|
|Workflow|20|87.05|79.36|95.74|207.03|
|SQL count|30|0.71|0.73|1.57|1.85|

PDF upload through extraction and metadata took 1123, 1278 and 2096 ms for 2, 12 and 32 pages (1322, 5316, 13321 bytes). Prior values 1438, 1234 and 1180 ms. Retrieval, dashboard and the largest ingestion sample were slower. The paired workflow reached 21.23 requests/s. Nearest-rank p95 with twelve samples equals the maximum. No causal inference from individual runs.

## Concurrent recommendations

Run python -m tests.load_final in a fresh test cluster with no worker. Three bursts per cohort with separate authenticated owners and five confirmed pages each. RSS is sampled at the end of each burst group, CPU averaged over the group. Small cohorts omit percentiles.

|Users|Requests|Errors|Elapsed s|Median ms|p95 ms|Requests/s|CPU %|RSS MiB|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|3|0|0.20|58.6|—|14.98|62.4|160.2|
|2|6|0|0.34|70.8|—|17.67|82.8|160.9|
|5|15|0|0.70|178.2|316.3|21.57|98.9|162.1|
|10|30|0|1.60|488.2|546.0|18.80|110.7|163.8|

All 54 HTTP responses succeeded. Throughput fell between five and ten owners as latency rose. Ten is the local pool plus overflow ceiling. No 20-user or saturation claim. The 4,000-claim arithmetic and two-book graph cases are correctness tests. Dense large graph timing, OCR load and longitudinal scale remain unmeasured.
