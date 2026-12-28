# Local extraction evaluation | 2026-12-27

## Corpus and protocol

All text and scans were generated for this project. Run `python -m tests.evaluate_documents` from the repository root with the README environment active. [Generator and reference text](../tests/evaluate_documents.py) use Windows Arial, a fixed noise seed and literal reference strings. The script prints JSON rows and writes private synthetic browser fixtures under .local/stage4-fixtures. The new PDF bytes may carry fresh internal identifiers on each run.

Development used separate short sentences to tune model resizing. Regression checks reuse evaluation inputs and adversarial files in [test_documents](../tests/test_documents.py). A first run exposed JPEG frame handling and a two-column reading-order miss. Both informed implementation. This is a controlled evaluation with reused examples, not an independent generalization study.

CER and WER are Levenshtein distance divided by the reference code-point or whitespace-token count. Both strings collapse whitespace before comparison. Preserve case and punctuation. CER is sensitive to combining characters. Neither metric tests indentation or table geometry. No score for the unlabeled blank. Durations use perf_counter per document, including first model load, excluding upload and subprocess start. Values are fractions.

| Fixture | Locations and method | CER | WER | Seconds | Decision |
|---|---|---:|---:|---:|---|
| Clean PDF | 2 native | 0 each | 0 each | 0.019 | accepted |
| Scanned PDF | 1 OCR | 0 | 0 | 3.492 | review image region |
| Mixed PDF | 1 native, 1 OCR | 0 each | 0 each | 0.954 | second page review |
| Two columns | 1 native | 0.186 | 0.5 | 0.005 | review reading order |
| Blank | 1 native observation | n/a | n/a | 0.010 | visually blank, review |
| EXIF rotated JPEG | 1 OCR | 0 | 0 | 0.636 | accepted |
| Noisy PNG | 1 OCR | 0 | 0 | 0.517 | accepted |
| English and French PNG | 1 OCR | 0 | 0 | 0.477 | accepted |
| Tabular spacing, equation and code | 1 native | 0 | 0 | 0.004 | review layout |
| Reflowable EPUB | 2 spine items | 0 each | 0 each | 0.045 | first review for script omission |
| Repeated PDF | 2 native | 0 each | 0 each | 0.005 | both flagged |
| Partial document | 1 native | 0 | 0 | 0.003 | supplied page accepted only |

## Results and limits

12/12 valid source fixtures returned structured observations. All 16 expected source locations matched their indexed anchors, with zero missing, duplicate-index or incorrect page associations. Repeated content occupied two different pages. Both were flagged. There were 8 accepted and 8 review locations. Of 15 labeled locations, 14 matched the normalized reference exactly. The single column-order challenge failed its labeled reading order. The engine alternated between columns instead of finishing the first column. It preserved blocks and flagged ambiguity. A source-order match is independent of correct text order.

All five OCR samples matched their short references. English and a short English/French line were exercised. Tamil text was preserved in the EPUB. The installed recognition route does not establish Tamil OCR support. No Tamil image accuracy claim. The rotated photo has an EXIF orientation tag. Untagged skew, real camera glare, handwriting and arbitrary rotations were not validated. On a separate tagged JPEG of the OTHER reference sentence, OCR before and after explicit EXIF transpose yielded CER and WER of 0 in both runs. No improvement was observed. Contrast adjustment was not isolated. No Akshar comparison was performed.

Regression checks detected all five malformed, encrypted, page-limit, image-limit and damaged-container inputs in test_damaged. Five unsafe archive variants and six filename, signature, MIME or size cases were rejected. The browser independently tested an unsupported extension and an overlong PDF evidence failure. No source reconstruction was attempted.

## Heuristics

Fewer than eight alphanumeric characters, replacement characters or unsuitable controls flag suspect text. Weak native pages render for OCR unless the minimum grayscale value is at least 250. OCR scores below 0.83 or absent scores flag review. These are conservative engineering heuristics, not probabilities. EXIF correction, maximum 1800-pixel resizing and contrast stretch below grayscale standard deviation 18 are recorded when applied. Native box alignment, large horizontal gaps, drawings, mathematical markers, visual regions, divergent evidence and identical text trigger review. PDF labels remain distinct from printed numbers. No claim of physical pagination is made for reflowable text. Printed-book gaps outside an uploaded excerpt cannot be determined.
