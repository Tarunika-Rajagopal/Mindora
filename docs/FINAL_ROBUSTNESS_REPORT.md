# Robustness observations

Evidence comes from the local regression suite and recorded browser flows. See STAGE_19_SECURITY_REPORT.md for the earlier fault scenarios and FINAL_PERFORMANCE_REPORT.md for methodology.

|Exercise|Observed outcome in covered cases|Boundary|
|---|---|---|
|Authentication, CSRF and ownership|Unauthorized requests rejected|No external penetration test|
|Invalid documents and interrupted writes|Validation and recovery assertions passed|No sustained hostile traffic|
|Repeated submissions and overlapping progress|Replay and union checks passed|Single database|
|Untrusted instructions and unavailable evidence|Bounded source checks passed, 20/20 negative probes abstained|Prepared examples|
|Transport failure and budget exhaustion|Gateway fallback and denial tests passed|Simulated failures|
|Transcription error|Correction and fallback available|User confirmation remains necessary|
|10 simulated readers|30 requests, zero errors at this level|Short run only|

Clean rerun using tests.evaluate_stage19 and tests.load_final. Ingestion took 1068, 1001 and 1043 ms for 2, 12 and 32 pages. Median / p95 ms for 12 observations each were ask 92.43 / 206.78, graph 35.29 / 56.91 and dashboard 36.37 / 50.17. SQL 30 observations 0.65 / 1.22. Workflow 20 observations 86.72 / 114.38 with 20.03 requests/s. Main run 10.33 s, peak RSS 611.9 MiB and CPU 202.9% across cores.

|Readers|Requests|Errors|Median ms|p95 ms|Requests/s|
|---|---|---|---|---|---|
|1|3|0|52.4|89.9|15.87|
|2|6|0|80.1|275.4|13.73|
|5|15|0|196.6|308.9|20.56|
|10|30|0|429.0|462.9|21.31|

Latency increased with concurrency. These short cohorts cannot predict queue saturation or uptime. No paid traffic during load testing.
