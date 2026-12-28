# Stage 6 | Domain contract

RequestPlan carries an inclusive local start, IANA timezone, Monday-first seven integer minute capacities, optional date replacements, and 1–8 distinct Goal records. Missing week requests a nonconfirmable time suggestion. Each active goal accepts a local begin, deadline or inclusive day count, priority 1–3, unit, optional document, extent, position, pace and support preference. Without a target the estimate runs forward for at most 366 days from calendar start. Revision fields identify the previous UUID, reason and explicit baseline confirmation.

Use 0 for unavailable days. Date exceptions replace rather than add capacity. Planning uses local dates without clock slots. ZoneInfo determines today, including across daylight saving changes. Each date carries its declared minute budget even on a clock-change day. Creation timestamps use PostgreSQL timestamptz and UTC sessions.

Page means physical edition page, using a reader boundary or the saved metadata count with a verification warning. PDF means file index including front matter. EPUB means ordered source spine position with an explicit sections/hour assumption. The API checks owner, document linkage, state, version, source checksum and location sequence. A selected upper boundary can shorten but never enlarge the uploaded extent. These units make no claim about printed numbering, text quality or full-book coverage. No photo-derived whole-book estimate. Unknown extent blocks confirmation.

Offset counts authorized units before the first remaining one. A job stores provenance and per-unit seconds. A slot is an inclusive integer range on one date. Jobs at the boundary have no work. Completed requires an explicit matching offset. Paused and discontinued work consumes no capacity. Stored offsets are planning inputs, never inferred reading events.

[Version history](ADAPTIVE_REPLANNING.md) · [Verification](STAGE_06_VALIDATION.md)
