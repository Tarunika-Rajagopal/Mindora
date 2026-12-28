# Integration guide

Use [the generated FastAPI contract](FINAL_OPENAPI.json) for 48 path templates, parameters, media types and declared request and response schemas. Some endpoints declare generic objects. For those, see the response example and test family linked in FINAL_REQUIREMENTS_TRACEABILITY.md. No claim that every dynamic field is typed in OpenAPI.

Use http://127.0.0.1:3000 and its same-origin rewrite. Register at /api/v1/auth/register, then log in at /api/v1/auth/login. Retain the HTTP-only cookie in that browser. GET /api/v1/auth/me verifies the current identity. POST /api/v1/auth/logout revokes the session. For writes the browser supplies the configured Origin and X-Biblion-Request header. Use JSON except multipart uploads. Never send a Sarvam credential to Next.

Example from the authenticated same-origin page, using an empty selection to avoid exporting records.

```js
const response = await fetch("/api/v1/dashboard", {
  method: "POST",
  headers: {"Content-Type":"application/json","X-Biblion-Request":"1"},
  body: JSON.stringify({books:[]})
})
const report = await response.json()
```

The response has an ISO asOf timestamp and books equal to []. GET /health on port 8000 returns {"status":"ok"}. GET /api/v1/reading/{book} returns edition, physical coverage and sources. GET /api/v1/reading/{book}/files/{doc} supplies the current stamp. Pass edition, stamp and document to POST /api/v1/reading/{book}/graph for nodes and edges, or add a question for /ask. Use the current evidence reference and unique submission ID for /practice/answer. Use the same UUID on an interrupted /workflow retry. See frontend/demo.mjs for concrete requests and UI verification.

Typical failures include 401 unauthenticated, 403 consent or origin, 404 missing or foreign resource, 409 stale scope, duplicate or budget, 413 oversize, 422 invalid input, 429 throttled and 503 unavailable. Inspect the message field. Do not retry rejected or ambiguous paid operations. Workflow accepts up to 30 new intents per owner per minute. See backend/security.py for registration and login throttles. Provider integration, schemas, limits and error handling are in FINAL_SARVAM_VERIFICATION.md.
