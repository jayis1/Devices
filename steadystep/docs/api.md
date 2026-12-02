# API

`POST /api/v1/status` accepts JSON status (node id, kind, sequence, uptime, battery, sensor/lamp status); rejects invalid fields and unknown kinds. `GET /api/v1/status` returns last received reports. Prototype has in-memory state and no user authentication; bind only to a trusted local network during evaluation. Production requires authenticated users, per-site authorization, TLS, durable queue and privacy/retention controls. MQTT forwarding is optional and disabled without explicit broker configuration.
