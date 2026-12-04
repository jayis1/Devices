# Protocol v1

Encoding: UTF-8 JSON, maximum 512 bytes, one message per datagram. Required fields: `schema` integer 1, `node_id` string 1–24 chars, `boot_id` string 1–16 chars, `seq` unsigned 32-bit integer, `kind` one of `intake`, `bin`, `health`, and `payload` object. `observed_at` is RFC3339 UTC or null when the node lacks synchronized time. Units are explicit: `mass_g` is relative calibrated grams; `distance_mm` is sensor distance. `category` is one of `reuse`, `repair`, `fiber_recovery`, `review`; these are volunteer selections, not machine classifications. `door_open` is boolean.

Deduplicate on `(node_id,boot_id,seq)`. A new random boot ID is required after reboot. Sequence wrap requires a new boot ID. Reject malformed JSON, unknown schema/kind, out-of-range values, unknown node IDs, and oversized datagrams. Do not execute commands from node packets. Gateway-to-cloud messages retain an `event_id` for idempotent ingestion. MQTT topics must be scoped per site/device with TLS and ACLs in production.

This prototype radio transport is unauthenticated. Do not deploy it on an untrusted site. Production framing, authentication, key lifecycle, time synchronization, and protocol fuzz testing are outstanding.
