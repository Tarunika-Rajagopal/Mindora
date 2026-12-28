# Notebook isolation

Owner identity comes from the existing authenticated principal. Session and note operations first verify library membership. Composite owner/book foreign keys constrain both tables and the optional session reference. Anchors require the same book's private resource. A changed stamp blocks attachment. Note text is rendered as text and downloads use JSON. No raw HTML, provider requests or automatic uploads. The same-origin mutation policy and no-store responses remain in force.

0007_study restricts updates to mutable columns. The app may delete annotations but cannot delete session history or edit anchor identity. The active-owner partial unique index backs the transaction lock. Tests cover a second user, a second book, concurrent stale writes, source deletion and role privileges. An authorized browser can copy visible data. A downloaded JSON export remains outside application deletion.
