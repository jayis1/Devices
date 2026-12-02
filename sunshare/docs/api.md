# Sensory contract

- `GET /api/v1/status`: returns `{ "nodes": [...], "stale_after_s": 180 }`; empty node list initially.
- `POST /api/v1/status`: development ingestion body `{id, kind, received_at, values}`. Reject unknown kinds, blank IDs, and non-object values. Production requires authentication and transport security; this scaffold does not implement either.
- MQTT, when enabled: publish latest sanitized node state to `sunshare/v1/site/{site_id}/node/{node_id}/status`; unique credential, TLS, broker ACL required.
- No command topic exists. API is observational only.
