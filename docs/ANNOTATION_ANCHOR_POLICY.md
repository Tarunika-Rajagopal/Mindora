# Source identity and selection

Printed references store the edition fingerprint and optional page and chapter. A mark requires a location. The API bounds pages against the known book length. Physical quotations remain user-supplied. Personal text stays separate from evidence.

For EPUB the current reader exposes a spine unit and block. Browser selection offsets use Unicode code points. The server reopens the authorized extraction, checks identity, range, block and exact selected substring, then stores the document UUID, checksum, version, structural location, offset and text. Open mark checks the fresh stamp before restoring that block and selecting matching text. No silent remapping. Invalidated entries retain historical references for inspection and deletion.

PDFs display raster pages. Mark PDF page stores the page reference alone. No OCR text selection is implied. The 32-unit cap applies to the entire PDF page count and EPUB spine, enforced by backend/ingestion/extract.py, epub.py, quality.py and the documents report constraint. It is not a per-batch allowance. Longer works can use physical references. No universal book-length support is certified. Frozen Stage 8 specifies no increased numeric cap.
