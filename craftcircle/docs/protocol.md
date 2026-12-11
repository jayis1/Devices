# Interfaces and operation

Material check-in event fields: protocol v=1, provisioned device ID, uint32 sequence, kind=material, category token, delta exactly +1 or -1. Station event uses kind=station and status ready/reset_needed/out_of_service. UTC receipt time belongs to gateway; node wall clocks are not trusted. MQTT topics are `craftcircle/v1/sites/{site}/events` and `/state`; events QoS 1, non-retained, payload <=1024 bytes. Deduplicate by (device, sequence); provisioning must prevent ID reuse. API demo validates the same semantic shape but keeps memory only; SQLite durability and actual MQTT bridge remain unimplemented.

Failure behavior: nodes should queue a bounded number of events and visibly signal overflow; stale station state is advisory, never proof of inspection. Hub restart must preserve journal in a deployed implementation; current demo does not. No network access means no acknowledged check-in. Never drive tools, HVAC, or safety systems.
