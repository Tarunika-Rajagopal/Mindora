# Reconciliation and recovery

Match the owner, library record and edition before considering any page mapping. Titles alone never join journeys. For PDF file pages [a,b] with explicitly supplied printed start p the corresponding interval is [p,p+b−a]. Reject conflicting offsets. This relies on the reader's assertion of consecutive printed numbering for that range. Leave covers, inserts or uncertain numbering unmapped. EPUB sections never convert to printed pages.

Union compatible intervals independently per source and for the printed edition. For example file page 2 mapped to printed 1 plus physical 1–2 gives two unique printed pages. Pages 4–5 alone give two unique pages and zero continuous pages. No proportional extrapolation across editions or partial documents.

PostgreSQL is authoritative across sessions. Open again to refresh another device's changes. Concurrent position writes with the same revision yield one success and one conflict. Reopen before moving after conflict. Event writes serialize per owner and use immutable UUIDs. A lost response can leave a pending request in tab session storage keyed to the book and edition. Retry after reconnect with the same payload or discard the local request and inspect server history. Discard does not reverse a committed event. Closing the tab may lose unsent data. No general offline file cache or background replication.
