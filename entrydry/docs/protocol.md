# EntryDry protocol v1

Transport payload is UTF-8 JSON, maximum 512 bytes. Required fields: v (integer, exactly 1), node (1–32 ASCII characters, `[a-zA-Z0-9_-]`), seq (uint32), ts (UTC Unix seconds or 0 unknown), kind (known enum). Optional value is finite numeric; unit is explicit string. Reject malformed, oversized, unsupported version, NaN/Inf, invalid node, and unknown kind. Sequence is modulo 2^32; receivers track duplicates/gaps per node. Timestamp does not establish trusted ordering because nodes lack authenticated time.

Kinds: `mat_sample` requires value 0..1 and unit `relative`; `door_open` requires value 0 or 1 and unit `bool`; `battery` requires 0..6000 and unit `mV`; `staff_checkin` is a staff-entered event (portable C parser currently validates the envelope only). Events are observations, not safety assertions.

BLE prototype framing and identity are not secured. CRC, if added at a lower transport layer, only detects accidental corruption. Production requires authenticated BLE pairing, unique per-device credentials, replay protection, encrypted MQTT/TLS with certificate validation, broker ACLs, bounded retention, and signed OTA with rollback. Never embed fleet secrets. MQTT events are QoS 1, non-retained at `entrydry/v1/{site}/{node}/event`; consumers must deduplicate because QoS 1 may redeliver.
