# Canonical metadata and provenance

## Field contract

[Domain models](../backend/catalog/domain.py) define immutable inputs, Edition and View. The API rejects unknown client fields. [Database schema](DATABASE_SCHEMA.md) describes the physical split between indexed columns and JSONB.

| Fields | Validation and meaning |
|---|---|
| title, subtitle, publisher, edition | Trimmed nonempty text up to 240 characters without ASCII controls. Only title is mandatory for manual creation. |
| authors, categories | Up to 12 text values each. Empty arrays indicate no supplied values. |
| published, precision, raw_date | Calendar-valid YYYY, YYYY-MM or YYYY-MM-DD. Precision is derived. Unsupported provider formats stay raw. |
| language, raw_language | Labels up to 80 characters. Known provider codes are normalized while retaining the original label. |
| pages | Optional strict integer from 1 to 100000. No default page count. |
| isbn, isbn10, supplied_isbns | Canonical ISBN-13, derived ISBN-10 if possible and up to 12 source strings of permitted form. |
| origin, record, work | Manual has no provider key. Open Library uses OL plus 1-15 digits and M for edition or W for work. Google uses a separate transient volume identifier. |
| retrieved, source_url, cover_id, cover_url | UTC observation or entry time. Links derive from validated identifiers. A cover ID is positive and at most 12 digits. |
| warnings, competing, description | Source issues and up to 24 competing claims. Optional description limited to 2000 characters. Missing descriptions remain null. |
| id, owner_id | View ID is a temporary candidate or permanent library UUID according to endpoint. Owner comes only from the authenticated session and is omitted from views. |

## ISBN and edition identity

Input accepts up to 32 characters including spaces and hyphens. Python removes separators and validates ISBN-10 with weighted modulo 11 including final X, or ISBN-13 with alternating 1 and 3 weights and the 978 or 979 prefix. Conversion recomputes the check digit. A 979 number has no ISBN-10 equivalent. Multiple distinct valid source ISBNs leave the canonical value unset with a warning. An ISBN search must confirm the exact normalized value.

A work groups editions. Neither work ID nor title uniquely identifies an edition. Identical observations excluding retrieval time collapse. Shared edition keys or ISBNs trigger comparison of populated bibliographic fields. Different claims remain visible with their source record and field. The reader selects a single snapshot. Per-owner uniqueness blocks duplicate ISBN or provider edition saves with HTTP 409. It never combines conflicting records automatically.

## Unknowns and ownership

Absent scalar values stay null and collections may be empty. Open Library author fallback uses the associated work's author names when available. The snapshot attributes the source at record level and does not distinguish each author field's upstream level. No unknown values are generated. Manual input carries manual origin and entry time. It requires no provider identity, uploaded material or file permission. The server rejects forged attribution.

## Stable identity contract

The library UUID is created once at insert and survives cache loss and new sessions. A future authorized ingestion operation must resolve that same UUID under the session owner and retain its metadata and attribution. An ISBN, title, temporary selection or work ID cannot replace the permanent UUID. No document linkage or ingestion was implemented or tested in Stage 3.
