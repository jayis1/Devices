# API

Run locally with `uvicorn main:app --host 127.0.0.1 --port 8000` from this directory. `POST /v1/events` accepts v1 JSON events and returns 202; malformed shapes return 422 and duplicate device/sequence returns 409. `GET /v1/state` returns accepted in-memory events. No authentication is implemented; bind loopback only. MQTT integration, persistent storage, TLS, per-device ACLs, retention/deletion, and site authorization are deployment work, not implemented.
