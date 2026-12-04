# Protocol and API

## Node report

JSON UTF-8 envelope, max 2048 bytes, one report per closed 900-second window. Required fields: `schema_version` (integer, currently 1), `node_id` (1–48 chars), `boot_id` (opaque random identifier), `sequence` (uint32), `observed_at` (RFC3339 UTC), `window_seconds` (900), `count_a_to_b`, `count_b_to_a` (uint32), `sensor_health` (`ok`, `fault`), and `quality` (`valid`, `degraded`, `unknown`). The gateway rejects unknown versions, malformed values, oversized payloads, and duplicate node/boot/sequence tuples.

MQTT topic: `crosssafe/v1/sites/{site_id}/nodes/{node_id}/reports`. Broker authorization must constrain each credential to its assigned node topic. Use MQTT over TLS with certificate validation; never ship shared secrets. No actuation commands exist in protocol v1.

## HTTP

- `POST /api/v1/reports` — authenticated gateway submits one JSON report; returns `202` for newly accepted, `200` with `duplicate: true` for a duplicate.
- `GET /api/v1/sites/{site_id}/latest` — returns latest report per node, with `stale: true` after 30 minutes.
- `GET /health` — process liveness only; it is not a site safety indication.

This minimal reference backend is in-memory and intended for local tests only; production deployment needs persistent storage, user authentication/authorization, rate limiting, TLS termination, retention/deletion controls, and audit logging without credentials or personal data.
