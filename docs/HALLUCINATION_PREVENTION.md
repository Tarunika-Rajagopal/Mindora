# Output controls

1. Authenticate, scope to the saved book and validate settings and lengths.
2. Resolve eligible source records and reject conflicting classification.
3. Send only closed label choices and ephemeral IDs if explicitly permitted. No raw instructions from files or goals.
4. Require one finished, bounded structured choice. No additional candidate fields.
5. Check the selected ID against the exact label's supporting set.
6. Treat labels as source observations. Never accept free-form model facts, author names, quotations, benefits or ratings.
7. Render plain React text and original templates. Avoid outcomes stated as certainties. User titles and goals remain user input.
8. On rejection keep local guidance and state the limitation.

[Provider tests](../tests/test_insights.py) include added author fields, invented quotations, certainty, unknown labels, wrong evidence, malformed payloads and truncation. This restricts output syntax and provenance. It cannot establish semantic truth. A misleading but syntactically valid label, quoted example or OCR error can still mislead. See [evaluation](BOOK_INTELLIGENCE_EVALUATION.md).
