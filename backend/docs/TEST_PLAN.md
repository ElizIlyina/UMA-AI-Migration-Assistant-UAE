# Test Plan — v0.1

## Current smoke test
- `/health` returns 200 and `status=ok`.

## Next required tests
- Intake schema accepts supported language / goal / arrival values.
- Intake rejects unsupported enum values and oversized fields.
- Intake persists session + profile in PostgreSQL.
- Session retrieval returns 404 for unknown UUID.
- Session retrieval returns profile for known UUID.
- Database unavailable produces readiness failure without masking the process health endpoint.
- Orchestrator returns `not_configured` until a provider is configured.
- Agent outputs must include citations or explicitly state that no verified source was found.
- Arabic / Russian text is preserved correctly.
- No endpoint accepts passport or Emirates ID scans / numbers in this MVP.
