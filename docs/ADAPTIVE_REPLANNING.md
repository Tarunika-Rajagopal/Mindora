# Revisions and future progress boundary

A reader has one effective version, the highest confirmed sequence. Version UUIDs, previous links, UTC creation times, revision reason, settings, pace basis, genre policy, validation and slots are append-only. The journey key is the existing library book UUID within its authenticated owner. There is no second active plan per title.

Reopen to revise availability, deadline, selected source, baseline, priorities, genre, pace or simultaneous books. The editor advances an elapsed start to today for review. Recheck deadlines. Explicitly confirm positions and remaining availability. Record missed days as excluded dates or a later start. Never increment positions from past plans. Pausing preserves membership and uses zero minutes. Resuming returns to the supplied position. Completion requires the end boundary. Discontinued and completed titles may be omitted in later versions.

One preview describes the whole replacement. Changes, expired signatures, mismatched settings and concurrent earlier confirmations invalidate it. The server serializes confirmation per owner, rereads commitments, reruns calculation and validation, then inserts version and members in one database transaction. Failure preserves the earlier schedule. Older plans are historical intentions only.

## Future Stage 7 contract, documentation only

A future authorized observation could supply an idempotent event UUID, journey UUID, edition or document ID and digest, unit, confirmed ranges, timestamp, observed duration, evidence source and mapping confidence. Resolve the session owner, reject mismatches, deduplicate ranges and events, and require review of uncertain mappings before deriving any remaining baseline. Reuse normal preview, validation and explicit version confirmation. No event ingestion, timers or progress subsystem exist in Stage 6.

## Stage 7 | Reading evidence

The [reading integration](READER_PLANNER_INTEGRATION.md) supplies confirmed contiguous offsets and optional compatible pace on request. Signatures now bind progress evidence. Refresh earlier previews. Explicit confirmation remains mandatory.
