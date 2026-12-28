# Speech evaluation

Live run with three nonprivate prompts synthesized locally with eSpeak NG loader 0.2.4. One sample per language mode. The tested WAVs were mono PCM 22.05 kHz. Developer reviewed transcripts against these reference words before querying the original synthetic Water flows east passage with Stage 9 retrieval. WER here case-folds, removes terminal punctuation and splits on spaces. No normalization across scripts.

| Reference | Returned transcription | Word edits | STT ms | TTS ms |
|---|---|---|---|---|
| Where does the water flow? | Where does the water flow? | 0/5 | 1329 | 1386 |
| தண்ணீர் எங்கே செல்கிறது? | தமிழ் எங்க செல்வியா? | 3/3 | 838 | 1034 |
| Water எங்கே செல்கிறது? | Water enge selgiradhu? | 2/3 | 863 | 1033 |

Pooled strict WER 5/11 (45.45%). A Latin transliteration counts as an error in this metric even if it conveys the same sounds. English matched exactly. Tamil recognition changed meaning and required manual correction. Corrected Tamil initially abstained. One 1503 ms translation returned Where does the water go? and matched the intended passage. Mixed input retained Tamil script after manual review. All three retrieved the same expected first item over a second distractor. The generated answers passed source checks and produced three valid WAVs via Bulbul. Speech synthesis length 48, 29 and 29 characters. Provider-only round trips total 2715, 3375 and 1896 ms respectively. Human review, local retrieval and playback are separate. No natural-speaker accuracy or perceived quality claim.

The Edge workflow uses node voice-check.mjs against python -m tests.browser_catalog --speech-replay with the live receipts and public fixture WAVs in ignored .local. No live external request from the browser. A fresh checkout requires equivalent local fixtures to replay. Developer checks via tests/test_voice.py use generated silence and HTTP mocks. Distinguish these from the seven live smoke requests. Real microphone recordings were excluded by consent. Supported context is a selected source across questions, without automatic conversational pronoun resolution. The written assessment association is completed with the Stage 11 quiz endpoint.
