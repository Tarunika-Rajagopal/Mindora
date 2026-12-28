# Stage 10

## 10.9 Stage 10 acceptance gates

| ID     | Criterion                                                      |
| ------ | -------------------------------------------------------------- |
| S10-01 | Prior baseline preserved                                       |
| S10-02 | Official voice requirements mapped                             |
| S10-03 | Official Sarvam speech documentation verified                  |
| S10-04 | Secure audio input operational                                 |
| S10-05 | Speech-to-text adapter implemented                             |
| S10-06 | Transcript validation operational                              |
| S10-07 | Approved multilingual workflow operational                     |
| S10-08 | Stage 9 retrieval reused                                       |
| S10-09 | Voice answers remain evidence-grounded                         |
| S10-10 | Translation preserves source attribution                       |
| S10-11 | Text-to-speech adapter implemented                             |
| S10-12 | Audio playback and cancellation operational                    |
| S10-13 | Microphone consent and privacy enforced                        |
| S10-14 | Audio resource and duration limits verified                    |
| S10-15 | Provider failures handled safely                               |
| S10-16 | Paid-usage budget guards verified                              |
| S10-17 | Actual voice workflow tested and live status reported honestly |
| S10-18 | Multilingual evaluation documented                             |
| S10-19 | Regression, security and documentation checks pass             |
| S10-20 | Stage 11 remains locked                                        |

## A–C | Decision, authorization and requirements

PASS for the scoped requirements below. Owner authorized conditional advancement after the preceding stage passed. The file manifest STAGE_10_BASELINE.json and unchanged frozen specification hashes document the boundary. Existing migrations preserved.

| Requirement | Priority | Stage | Frozen scope | Check |
|---|---|---|---|---|
| FR-M06-006 | COULD | 10 | Optional read-aloud functionality. | Read-aloud runs only on request. |
| FR-M08-001 | MUST | 10 | Voice-based questions. Speech-to-Text. Text-to-Speech. Conversational learning. Spoken explanations. | Transcribe a question, preserve follow-up context and speak only a validated reply. |
| FR-M08-002 | MUST | 10 | Voice notes. | Save a confirmed voice note to the intended book. |
| FR-M08-003 | MUST | 10,11 | Voice-based assessment responses. | Attach a confirmed oral response to the intended question. |
| FR-M08-004 | MUST | 10 | Voice-based reading progress updates. | A confirmed spoken range updates only its journey. |
| FR-M08-005 | MUST | 10 | Tamil, English and mixed-language interaction. Text fallback when voice services are unavailable. | Test all three language modes and disable speech to exercise text fallback. |
| FR-M09-002 | MUST | 10 | Voice notes. | A voice entry retains the confirmed transcript. |
| FR-M10-002 | MUST | 10 | Voice-based progress updates. | Confirm spoken progress before changing the record. |

## D–L | Implementation, interface and evidence

Resumed after the key was supplied and INR 15 authorized. Confirmed 1100.00 → 1099.69 credits in billing and closed the hold. Actual synthetic smoke tests made three recognition, one translation and three synthesis calls. No private data. See STAGE_10_EVALUATION.md for recognition errors and separate offline playback testing. Nine Edge workflows passed, including voice correction, playback, note creation and explicit printed progress. The mobile notebook selectors were scoped after the new input exposed an ambiguous text field. No schema change, existing usage ledger reused at runtime. Speech endpoints and limits are in MULTILINGUAL_VOICE_ARCHITECTURE.md. The oral assessment link requires the Stage 11 question ID and follows there.

## M–P | Regression, quality and files

Backend regression via python -m pytest -q --tb=short passed 200 with zero failures or skips (190 preceding and 10 new). Ruff check and format --check backend tests, python -m pip check, npm run lint, npm run typecheck, npm run build and npm ls --all passed. Alembic current and check on dev, test and migration_test and disposable migration cycles verified. Private file scan and frozen hash comparison passed.

Added backend/speech.py, backend/voice.py, frontend/voice-check.mjs and tests/test_voice.py. Updated backend/main.py, backend/insights/provider.py, frontend/app/library/reading.tsx, frontend/study-check.mjs, frontend/tutor-check.mjs and tests/browser_catalog.py.

New or completed documents in docs include STAGE_10_BASELINE.json and MULTILINGUAL_VOICE_ARCHITECTURE.md, SARVAM_STT_INTEGRATION.md, SARVAM_TTS_INTEGRATION.md, VOICE_TRANSLATION_POLICY.md, VOICE_PRIVACY_AND_CONSENT.md, STAGE_10_EVALUATION.md, STAGE_10_API_BUDGET.md, STAGE_10_VALIDATION.md.

## Q | Evidence keyed to the verbatim checklist

| Gate | Status | Test or inspection and result | Document | Scope limit |
|---|---|---|---|---|
| S10-01 | PASS | Stage 9 manifest and full pytest | [STAGE_10_VALIDATION.md](STAGE_10_VALIDATION.md) | Local baseline |
| S10-02 | PASS | Frozen FR table and browser routes | [MULTILINGUAL_VOICE_ARCHITECTURE.md](MULTILINGUAL_VOICE_ARCHITECTURE.md) | Assessment endpoint belongs to Stage 11 |
| S10-03 | PASS | Official REST docs and live responses | [SARVAM_STT_INTEGRATION.md](SARVAM_STT_INTEGRATION.md) | Account-specific quotas can change |
| S10-04 | PASS | test_audio invalid WAV and consent tests | [VOICE_PRIVACY_AND_CONSENT.md](VOICE_PRIVACY_AND_CONSENT.md) | 15 s mono |
| S10-05 | PASS | Three live STT receipts | [SARVAM_STT_INTEGRATION.md](SARVAM_STT_INTEGRATION.md) | Synthetic voices |
| S10-06 | PASS | Corrected Tamil in voice-check.mjs | [STAGE_10_EVALUATION.md](STAGE_10_EVALUATION.md) | Manual review |
| S10-07 | PASS | Three language modes in browser and adapters | [STAGE_10_EVALUATION.md](STAGE_10_EVALUATION.md) | One each |
| S10-08 | PASS | Same selected source queried in Edge | [MULTILINGUAL_VOICE_ARCHITECTURE.md](MULTILINGUAL_VOICE_ARCHITECTURE.md) | Source context only |
| S10-09 | PASS | test_voice_permissions rejects arbitrary synthesis | [SARVAM_TTS_INTEGRATION.md](SARVAM_TTS_INTEGRATION.md) | Local tutor limits |
| S10-10 | PASS | Tamil query translation and first passage retrieved | [VOICE_TRANSLATION_POLICY.md](VOICE_TRANSLATION_POLICY.md) | Translation optional |
| S10-11 | PASS | Three live WAV responses | [SARVAM_TTS_INTEGRATION.md](SARVAM_TTS_INTEGRATION.md) | Default voice tested |
| S10-12 | PASS | Edge play, repeat and stop | [STAGE_10_EVALUATION.md](STAGE_10_EVALUATION.md) | Recorded outputs |
| S10-13 | PASS | Explicit browser permission and cleanup inspection | [VOICE_PRIVACY_AND_CONSENT.md](VOICE_PRIVACY_AND_CONSENT.md) | No personal microphone used |
| S10-14 | PASS | test_limits and test_audio | [SARVAM_STT_INTEGRATION.md](SARVAM_STT_INTEGRATION.md) | PCM normalization |
| S10-15 | PASS | test_no_retry 403, 429 and 503 | [SARVAM_STT_INTEGRATION.md](SARVAM_STT_INTEGRATION.md) | Mock failures |
| S10-16 | PASS | test_voice_permissions and smoke receipts | [STAGE_10_API_BUDGET.md](STAGE_10_API_BUDGET.md) | One-off budget closed |
| S10-17 | PASS | Actual STT and TTS plus separate Edge replay | [STAGE_10_EVALUATION.md](STAGE_10_EVALUATION.md) | No continuous live browser loop |
| S10-18 | PASS | Reference word edit review | [STAGE_10_EVALUATION.md](STAGE_10_EVALUATION.md) | Tiny development sample |
| S10-19 | PASS | Regression, billing and privacy audit | [STAGE_10_API_BUDGET.md](STAGE_10_API_BUDGET.md) | Shared account display |
| S10-20 | PASS | Scope diff before progression | [STAGE_10_VALIDATION.md](STAGE_10_VALIDATION.md) | Conditional release |

## R–T | Frozen acceptance, limitations and control

Exercise Tamil, English and mixed speech with correction and text fallback. PASS within the evidence and limits above. No authorization carries over for paid API usage. Stage 11 stayed locked through certification. Release under the owner’s conditional instruction after PASS.
