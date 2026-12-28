# Stage 15–19 traceability

| 15 | Intelligent Resume and Book Recovery | Demonstrate voluntary restart and suppression after pause or discontinuation. |

Recovery service and reader controls, inactivity and suppression tests

| FR-M15-001 | MUST | 15 | Detect reading inactivity using reliable initial rules. Provide non-punitive encouragement. Generate progress-specific recaps. | A qualifying gap offers a neutral restart at the saved position. |

| FR-M15-002 | COULD | 15 | Conduct optional recall checks. | Declining the check leaves recall unchanged. |

| FR-M15-003 | MUST | 15 | Identify forgotten concepts. Generate audio recaps. Recalculate remaining reading schedules. | A missed concept informs an authorized audio recap and remaining schedule. |

| FR-M15-004 | MUST | 15 | Respect voluntary pause or abandonment decisions. | Suppress recovery for paused or discontinued journeys. |

| 16 | Knowledge Application and Final Assessment | Demonstrate relevant practice and optional teach-back with separate completion and learning evidence. |

Practice and teach-back, oral and written evidence tests

| FR-M17-001 | MUST | 16 | Practical learning activities. Technical coding exercises when appropriate. Real-life scenarios. | Match an exercise or scenario to the chosen genre and goal. |

| FR-M17-002 | MUST | 16 | Reflection questions. Application-focused assessments. Personal goal connections. Feedback on practical decisions. | Evaluate a practical decision and offer an appropriate reflection. |

| FR-M18-001 | COULD | 16 | Optional genre-appropriate final assessment. | Declining leaves book completion intact. |

| FR-M18-002 | MUST | 16 | Written explanations. Oral explanations. AI follow-up questioning. Concept recall evaluation. Practical understanding evaluation. | Compare written and spoken teach-back with a relevant follow-up and separate recall and use judgments. |

| FR-M18-003 | MUST | 16 | Knowledge gap report. Post-completion revision suggestions. Completion report. | Report supported gaps and suggest review without assuming mastery. |

| 17 | Final Reading Intelligence Dashboard | Reconcile dashboard and exports to owner records including empty histories. |

Owner dashboard and export reconciliation

| FR-M19-001 | MUST | 17 | Personal reading library. Multiple active book journeys. Per-book progress bars. Planned and completed sessions. Reading time. | Compare two books, their session counts and time with saved records. |

| FR-M19-002 | MUST | 17 | Assessment history. Revision status. Knowledge graph access. Learning reports. | Open the corresponding assessment, revision, graph and learning records. |

| FR-M19-003 | MUST | 17 | Personalized encouragement. Data exports. | Check that encouragement and export match the owner’s history. |

| 18 | Autonomous Orchestration and API Gateway | Exercise gateway denials, budget reservations, timeouts and idempotent recovery. |

Gateway policy and ledger concurrency tests

| FR-M20-001 | MUST | 18 | Workflow routing. Controlled AI-agent coordination. Deterministic decision enforcement. API gateway. | A proposed action goes through the gateway and cannot override Python. |

| FR-M20-002 | MUST | 18 | Usage ledger. Credit-budget protection. | A reservation prevents a competing request from exceeding the cap. |

| FR-M20-003 | MUST | 18 | Retry and timeout management. API health monitoring. Error handling. Safe workflow recovery. | Simulate an outage and verify bounded attempts and single recovery. |

| FR-M20-004 | MUST | 18 | Access-control validation. Source-grounding validation. Reading-position validation. Audit records. | Deny wrong-owner, unsupported and future-context actions and inspect redacted audit reasons. |

| 19 | Complete Testing, Security and Robustness | Run integrated correctness, quality, security, resilience and usability evaluations and resolve mandatory failures. |

All modules, edge cases and evaluation categories. Verify all NFRs against evidence.

