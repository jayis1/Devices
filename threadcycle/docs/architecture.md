# ThreadCycle Architecture

Purpose: help volunteer-run textile reuse sites coordinate item intake and bin capacity. The system records an explicit volunteer classification, not an inferred garment condition. Out of scope: donor/recipient identity, clothing recognition, safety or hygiene certification, automated sorting, actuators, and disposal decisions.

Node roles: intake node measures relative mass and records a human-selected destination; bin nodes measure distance to contents and report an approximate fill band; gateway timestamps/deduplicates events, serves the site-local view, and syncs summary events. ESP-NOW is selected for short-range low-overhead site links; Wi-Fi/TLS MQTT is optional uplink. Local operation does not depend on WAN or cloud.

Freshness: intake events are append-only and carry boot ID + monotonic sequence. A replayed event ID is ignored. Bin observation age >10 minutes is stale and represented as unknown. Gateway restart must preserve its event queue in a future implementation; current sample code does not implement durable storage. On radio/cloud loss, retain local readings where available, show explicit offline state, never infer a missing bin is empty, and never issue remote control commands.

Power and safety: USB SELV only. Keep electronics enclosed and away from liquid/textile contact. Load-cell values are relative estimates, not trade measurements. Site staff must inspect every item and maintain manual sorting practices. All measurements and power assumptions require bench validation before deployment.

Threat model: prototype is intended for a trusted, supervised local site. ESP-NOW sample framing is unauthenticated; production use requires per-node provisioning, authenticated encryption/replay protection, secure boot/update, TLS MQTT, narrow broker ACLs, and network isolation. No secrets are committed. Collect no personal information. A deployment should define retention, access, and deletion policies with the site.

Implementation status: the protocol header and reference code are examples; actual ESP-IDF radio/HX711/ToF drivers, persistent queue, authenticated commissioning, KiCad design, and physical validation remain unimplemented. This is not a build-ready product.
