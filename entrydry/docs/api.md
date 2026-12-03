# EntryDry architecture and API

Flow: analog electrode sampling and reed transitions -> low-power BLE node observations -> gateway freshness/deduplication queue -> optional MQTT -> FastAPI prototype -> staff UI. Gateway stores a bounded queue locally; cloud is optional. No actuation, person detection, raw audio, or imagery. Relative mat readings need site calibration and must never be treated as proof of dry flooring.

Prototype API: `POST /events` accepts the shared event JSON; `GET /events` returns received events. In-memory only; no authentication, persistence, TLS termination, or broker integration. Bind to loopback for local experiments. Production deployment requires authorization, site/node ACLs, input rate limits, persistence/retention controls, TLS, MQTT ingestion, and audit/deletion design. API output is maintenance context only.
