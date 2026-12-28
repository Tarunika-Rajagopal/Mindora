# API reconciliation

| Window | Live operations | Success / failed | Evidence |
|---|---|---|---|
| Stage 10 | 3 STT, 3 TTS, 1 translation | 7 / 0 | Prior account 1100.00 to 1099.69 credits. Observed change 0.31, shared account. See STAGE_10_API_BUDGET.md. |
| Stages 15–19 | None | 0 / 0 | No renewed allowance |
| Stage 20 | sarvam-105b, two JSON cases | 2 / 0 | 141 input and 26 completion tokens, zero retries. ₹1 inclusive authorization closed. |

Current start 1,099.69 credits per project owner. No new balance observation after the calls. No extra STT, TTS, OCR, translation, audio duration or document pages. Token estimate (141 × ₹10 + 26 × ₹25) / 1,000,000 = ₹0.00206 before tax and rounding using [published uncached rates](https://docs.sarvam.ai/api/getting-started/pricing). Actual debits unknown. No currency-to-credit conversion assumed. Separate one-time verification receipts only, no open request allowance. Protected reserve 450 credits was never authorized for use. Nine known successful live calls across the two windows. No live budget is bundled with the package.
