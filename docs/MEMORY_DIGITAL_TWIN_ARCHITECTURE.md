# Recall practice

Open a supported document and choose Recall practice → Plan review. Try to recall each term, reveal its original evidence, then explicitly rate the effort. POST /api/v1/reading/{book}/memory projects current eligible concepts. /memory/rate accepts one rating or withdrawal plus document, stamp, edition, term, event UUID and expected revision. No future-stage book recovery or background inference.

0009_memory adds review_events. Owner-qualified book and document references and a unique UUID protect the append-only ledger. The role can read and append only. Source deletion cascades. Current permissions and confirmed scope filter the projection on every request. Quiz assessment IDs and evidence references link the scheduling decision back to the original book.
