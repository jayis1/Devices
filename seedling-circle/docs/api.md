# Local API contract

Reference base URL `http://127.0.0.1:8000` for development only; do not expose without TLS and operator authentication.

- `GET /health` → `{"status":"ok"}`
- `POST /events` accepts the protocol v1 JSON body. Returns 201 for a new event, 200 with `duplicate: true` for a repeated `(node_id,boot_id,sequence)` tuple, 422 for invalid schema.
- `GET /events` returns accepted recent events, newest first; stale status is computed from `observed_at`.

No PII fields or control routes are defined. The reference service uses in-memory storage and is not durable; the gateway design calls for SQLite persistence, which is not yet implemented. MQTT broker integration and authentication are not implemented in the reference code.