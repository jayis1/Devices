# API v1

`POST /api/v1/events` accepts one protocol v1 event and returns accepted/duplicate. `GET /api/v1/sites/{site_id}/latest` returns per-node latest event with stale flag; `GET /health` reports process liveness only. Reference backend is in-memory and unauthenticated for local tests only; do not expose to a network. Production must add authenticated site scoping, persistence, TLS termination, rate limits, retention/deletion and audit controls.
