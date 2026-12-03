# Protocol contract (prototype)

BLE manufacturer data is little-endian: version u8=1, role u8 (1 frame, 2 puck), boot_nonce u16, sequence u16, event u8 (1 heartbeat, 2 opened, 3 lux, 4 reviewed, 5 attention), value u16, CRC-16/CCITT u16. Maximum encoded payload 12 bytes. Unknown versions/events, wrong lengths, CRC errors, stale/duplicate sequence numbers are discarded. CRC detects accidental corruption only; BLE broadcast is observable and forgeable. Production requires authenticated encrypted connections or application-layer signatures and secure provisioning.

Gateway event JSON: `schema_version`, `site_id`, `node_id`, `boot_nonce`, `sequence`, `event`, `value`, `observed_at` (RFC3339 UTC or null), `time_quality` (`synced`/`uncertain`). MQTT topic `civicboard/v1/{site_id}/events`; device publish-only ACL; dashboards subscribe only after authorization. MQTT QoS 1; duplicate delivery deduplicated on `(node_id,boot_nonce,sequence)`. TLS certificate verification required. Payload limit 1 KiB; no wildcard clients. Cloud credentials must be provisioned outside source.

Units: illuminance in lux, status values enumerated (not inferred occupancy). Expiry: 24 hours for frame heartbeat. Missing/stale data means unknown, not available or reviewed. Gateway queues at most 256 records, drops oldest on overflow and emits queue-overflow health state.
