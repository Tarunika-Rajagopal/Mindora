# Answer playback

[Bulbul REST](https://docs.sarvam.ai/api-reference/text-to-speech/convert) uses POST /text-to-speech. Send bulbul:v4-flash explicitly and request 22050 Hz WAV. Accept only the default or listed allowlisted personas. A speaker ID and a language are distinct. Only the default voice was live tested.

The server re-runs a local Stage 9 query under the same owner, checks the citation and rejects empty or stale evidence, conflicting language and arbitrary text fields. Only the cited quote or validated teaching frame of up to 300 characters can be sent after consent. Service maximum is 2500 characters. Validate the returned WAV before exposing it. Native controls, replay from memory and stop do not reissue synthesis. If disabled or unsuccessful retain the text.
