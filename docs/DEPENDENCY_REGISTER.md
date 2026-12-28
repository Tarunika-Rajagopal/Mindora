# Dependency register

## Stage 2 additions

The following selections supersede the Stage 1 deferrals below. A wheel-only pip dry run with the existing pins succeeded on Windows x64 Python 3.13.3. No existing Python pin or frontend direct version needed replacement. The updated requirements file freezes all 38 distributions. npm retains package-lock.json.

| New direct package | Verified version | Reason |
|---|---|---|
| SQLAlchemy | 2.0.59 | PostgreSQL ORM, transactions and pooling |
| Alembic | 1.20.1 | Versioned DDL and metadata comparison |
| psycopg and psycopg-binary | 3.3.11 | Native Windows PostgreSQL driver with bundled client |
| argon2-cffi | 25.1.0 | Salted Argon2id passwords |
| email-validator | 2.4.0 | EmailStr syntax and normalization |
| playwright-core | 1.66.1 | Stage 2 browser test using installed Edge. Node >=20 satisfied by 24.15.0. No browser download. |

New Python transitives include Mako 1.4.3, MarkupSafe 3.0.4, argon2-cffi-bindings 26.2.0, cffi 2.1.1, pycparser 3.12, greenlet 3.5.6, dnspython 2.9.2 and tzdata 2026.6. Recheck platform wheels before changing Python. Review bundled PostgreSQL client updates separately from server updates.

## Stage 1 history

The following are required for the chosen Stage 1 environment. Python direct and transitive pins are in backend/requirements.txt for Windows x64 Python 3.13.3. frontend/package.json pins direct packages and package-lock.json records transitive versions and integrity for npm ci. Auxiliary packages follow their parent dependency and are not separate feature selections.

| Installed | Role and compatibility |
|---|---|
| FastAPI 0.168.5, Pydantic 2.14.4, Uvicorn 0.58.0 | [ASGI application](https://fastapi.tiangolo.com/tutorial/first-steps/), validated configuration and local server. Import, pip check and HTTP tested. |
| Pytest 9.2.0, HTTPX 0.29.0, Ruff 0.17.8 | Tests, direct ASGI transport and Python style. Avoid deprecated Starlette HTTPX TestClient adapter. |
| Next.js 16.5.3, React and React DOM 19.3.1 | [App Router](https://nextjs.org/docs/app/getting-started/installation), Node minimum 20.9 met by 24.15.0. Keep React pair aligned. |
| TypeScript 5.9.3, @types/node 24.19.5, @types/react 19.3.4 and @types/react-dom 19.3.0 | Strict compiler and matching major declarations. |
| Tailwind CSS and @tailwindcss/postcss 4.3.5 | [PostCSS adapter](https://tailwindcss.com/docs/installation/using-postcss) and CSS import. No legacy configuration needed. |
| ESLint 10.17.0, @eslint/js 10.0.1, typescript-eslint 8.77.0, @next/eslint-plugin-next 16.5.3 | Flat JS, TS and Next rules. Full preset had ESLint 9-only peers. Direct plugin matches Next. |
| Git 2.53.0.windows.3, PostgreSQL server and utilities 18.4 | Pre-existing tools for local history and isolated SCRAM check. Persistence deferred to 2. |

## Deferred selections

No versions selected or installed here for the following future capabilities. R means planned core direction and C means conditional. Verify exact releases and licenses against runtime and deployment at the listed stage. No model downloads.

| Stage | Status and dependency | Purpose and compatibility gate |
|---|---|---|
| 2 | R SQLAlchemy, Alembic, PostgreSQL driver | ORM, migrations and database transport must agree on dialect, PostgreSQL 18 and Python wheels. |
| 3 | R metadata clients | Google Books and Open Library candidates. Verify terms, identifiers and quotas before requests. |
| 4 | R PyMuPDF, EbookLib | PDF extraction and EPUB structure. Check packaging, licensing and safe parsing. |
| 4 | R PaddleOCR, OpenCV, Pillow | OCR and image preparation. Verify native wheels, CPU runtime, image limits and language coverage before choosing model files. |
| 4–15 | R approved Sarvam services, C Samvaad | [IDs and contracts](PROVIDER_CAPABILITY_REPORT.md). Parse selective only. No provider SDK required now. |
| 6 | C Google OR-Tools | Constraint solving only if deterministic scheduling needs it and binary wheels match. |
| 7 | R PDF.js, epub.js, responsive PWA | Browser rendering, workers and stable anchors. Verify Next client boundaries and offline isolation. |
| 8–9 | R Sentence Transformers, BM25, Qdrant | Similarity and hybrid retrieval. Verify embedding dimensions, CPU memory, tokenizer, vector index and client compatibility. [Qdrant deployment](https://qdrant.tech/documentation/installation/) requires suitable storage and supported runtime. No CLI or Docker detected, 6333/6334 availability and service unverified. |
| 9–10 | C WebSockets and additional audio libraries including FFmpeg | Streaming and codecs only if needed. Verify browser formats, server support and limits. |
| 11–12 | R genre assessment policies | Python rules and validated provider output. No additional framework selected. |
| 13 | R Py-FSRS | Memory scheduling. Confirm Python support, API and reproducible timestamp handling. |
| 14 | R NetworkX and React Flow, C Neo4j | Graph operations and visualization. Check browser peer versions and graph size. Neo4j requires explicit justification and approval. |
| 9–15 | C spaCy, NumPy, Pandas, Scikit-learn | Language pipelines, numerical analysis, tabular evaluation and prediction only where justified. Check binary ABI, language packs and adequate validated behavioral data. |
| 17 | R Recharts | Charts. Verify React 19 peer range. |
| 18 | R LangGraph, C Redis | Python-controlled orchestration and optional job/cache support. Validate Pydantic interoperability, persistence and isolation. |
| 19–20 | R Playwright, Vitest for planned test coverage, Docker and Compose for packaging, C GitHub Actions | Check browser binaries, Node support, virtualization and CI permissions before use. No browser suite or containers needed for the current SSR check. GitHub remote deferred until authorized. |

## Stage 3

No new installation required for this validation. The catalog uses HTTPX, Pydantic, SQLAlchemy, Alembic, PostgreSQL JSONB and Python standard library ISBN and ranking code. Browser checks use playwright-core and installed Edge. The production build reported Next.js 16.5.3.

Stage 3 runtime uses Open Library over HTTPX. Google Books is a dormant adapter tested through HTTPX MockTransport. No Google SDK, cloud project, OAuth dependency or paid provider is required. See the [provider audit](METADATA_PROVIDER_REPORT.md).

## Stage 4 | 2026-12-27

Wheel-only pip resolution ran against the existing 3.13.3 Windows x64 environment with the original pins as constraints. Installation retained Python and the existing virtual environment. All 25 added distributions, including transitive dependencies, are pinned in [requirements](../backend/requirements.txt). pip check passed. Pre-install checks found 142946136064 bytes free disk, 9398880 KiB free physical memory and 4731 MiB free on the RTX 3050 6 GB. CPU execution requires no GPU downloads.

| Component | Version and decision |
|---|---|
| PyMuPDF | 2.3 Windows ABI3 wheel. [License](https://pymupdf.readthedocs.io/en/latest/about.html) is AGPL or commercial. Review downstream distribution and hosting obligations before release. No public deployment. |
| EPUB | Python ZIP plus defusedxml 0.7.1, PSF license. Explicit limits and direct spine validation avoid another archive abstraction. EbookLib not required. |
| RapidOCR | 3.10.1 [Apache-2.0](https://pypi.org/project/rapidocr/) with bundled PaddleOCR PP-OCRv6 small ONNX models. SHA-256 checks precede model loading. Full PaddleOCR 3.8.0 and PaddlePaddle 3.3.1 Windows wheels were available. The lightweight CPU inference path avoids a second training runtime. The older rapidocr-onnxruntime 1.4.4 distribution excludes Python 3.13. |
| ONNX Runtime and OpenCV | onnxruntime 1.32.0 MIT and opencv-python-headless 5.1.0.95 Apache-2.0. CPU only, no GUI or CUDA. |
| Pillow | 13.0.0 MIT-CMU. PyPI listed [GHSA-rr9w-vmjp-9cg9](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) concerning ImageMath integer arithmetic. This pipeline restricts photos to JPEG and PNG and uses no ImageMath expressions or TIFF. Continue patch review. |
| Transport and controls | python-multipart 0.0.37 for forms and psutil 7.2.2 for process monitoring. HTTPX stays pinned for Sarvam. No new frontend dependencies. |

[Evaluation](DOCUMENT_EXTRACTION_EVALUATION.md) covers CPU timings and language limits. Wheel availability and this targeted license and advisory check do not imply a comprehensive supply-chain audit.

## Stage 6 | Reading planner

No new dependencies. Python zoneinfo uses installed tzdata 2026.6 on Windows. All 63 backend requirements matched the project environment. Existing SQLAlchemy, Alembic, Pydantic, React and Playwright Core were reused. No OR-Tools requirement. See [dependency inventory](STAGE_06_BASELINE.json).

## Stage 7 | Reading evidence

No package or lock changes. The existing Python 3.13 environment uses pymupdf==2.3 in the bounded subprocess and defusedxml==0.7.1 for EPUB ingestion. Existing React, browser PNG decoding and Playwright Core suffice. See [reader](DIGITAL_READER_ARCHITECTURE.md) for limits. Prior license and distribution conditions still apply.
