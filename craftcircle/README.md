# CraftCircle

CraftCircle coordinates shared craft-material stock and project-station readiness in volunteer-run maker workshops. It is a local-first prototype: a steward records material arrivals and withdrawals at a dock, project beacons provide explicit station check-ins, and a hub presents an aggregate status board. It does not identify people, identify materials automatically, control tools, or certify safety.

## Need and scope

Small community workshops often lose time discovering whether common consumables are available and whether a shared station has been reset. Existing inventory systems require manual searches; CraftCircle offers a quick physical check-in and an at-a-glance, freshness-aware board. Unlike tool-library checkout systems, CraftCircle tracks anonymous material categories and station readiness, not individual tools or borrowers. Unlike repair-event coordination, it is intended for ongoing shared workshops.

Acceptance target for a prototype: accept a valid material delta and station check-in locally, display current totals with their update time, reject malformed or duplicate events, and retain operation during internet loss. No usage data or identity leaves the local network by default.

## Nodes and architecture

1. Workshop Hub: Raspberry Pi Zero 2 W (Linux gateway), local SQLite event journal, MQTT broker, FastAPI service, and optional React Native client. A UPS is not assumed; after restart, persisted records remain available.
2. Material Dock: ESP32-C6 development board, two debounced buttons (add/remove one configured category), status LED, Wi-Fi MQTT over TLS in deployment. Buttons are explicit volunteer actions; no load-cell estimate is represented as exact stock.
3. Project Beacon: ESP32-C6 development board, three buttons (ready, needs reset, out of service) and status LED, Wi-Fi MQTT over TLS. Each beacon is configured with a site-assigned station ID, not a person.

Nodes publish JSON events to `craftcircle/v1/sites/{site}/events`; hub publishes derived state to `craftcircle/v1/sites/{site}/state`. MQTT QoS 1, non-retained events, bounded payload (1024 bytes), per-device credentials and broker ACLs are required in deployment. Local demo may use a broker on an isolated network; never expose anonymous MQTT to the internet. This prototype's Wi-Fi event transport is not end-to-end secure on an untrusted LAN. HTTPS/TLS and credential provisioning are deployment requirements, not implemented enrollment features.

Offline nodes queue a bounded number of events in flash; when full, indicate error and require steward reconciliation rather than silently pretending to have recorded them. Hub timestamps receipt in UTC and marks data stale after 24 hours. Event IDs are monotonically increasing per provisioned device and deduplicated; a reset/replacement requires re-enrollment and a new device ID. No actuator commands are sent. If hub or network is unavailable, physical check-ins cannot be considered recorded.

## Hardware and pin assignments

Reference prototype only: ESP32-C6-DevKitC-1 powered from regulated 5 V USB. GPIO 4/5 are active-low add/remove buttons to ground with internal pull-ups on Material Dock; GPIO 4/5/6 are active-low buttons on Project Beacon. GPIO 8 drives a low-current LED through 1 kΩ to ground on each node. Board USB provides programming/debug. Do not connect external loads or mains. Debounce in firmware (30 ms) and emit one event on stable press. Hub is a standard 5 V USB-powered Pi Zero 2 W; use a reputable supply and enclosure appropriate to the workshop.

The `schematic/` directory documents these dev-board-level wiring references; no PCB layout, fabrication-ready KiCad design, EMC/RF validation, or safety certification is claimed. Verify exact board revision pin availability before assembly.

## BOM

See `hardware/bom/`. Entries list prototype board-level parts and quantities; the development board integrates its processor, radio, regulator, and programming interface. Availability and substitutes must be checked at procurement. No battery or mains circuitry is used.

## Software

- `firmware/common/protocol.h`: shared event contract and bounded validation helpers.
- `firmware/material_dock/main.c`, `firmware/project_beacon/main.c`: ESP-IDF component entrypoint examples; hardware integration and TLS provisioning are prototype tasks.
- `software/dashboard/`: FastAPI event validation and state endpoint. SQLite is the local journal; never expose it without authentication/network controls.
- `software/ml-pipeline/`: deterministic synthetic-data stockout-risk baseline demonstration only. It is not trained on workshop data and must not drive decisions.
- `software/mobile-app/`: React Native integration stub; not a finished application.

## Privacy, reliability and threat model

No cameras, microphones, personal identifiers, or member-level histories. Site operators choose categories and retention; default local event retention is 30 days, then aggregate counts may be retained only by explicit site policy. Provide an operator export/delete procedure before deployment. Threats include a physically accessible node, compromised local Wi-Fi, forged/replayed events, and stolen operator credentials. Prototype safeguards are payload validation, device IDs, sequence deduplication, and TLS/ACL requirements; these do not replace authenticated enrollment, key rotation, or physical tamper resistance. Do not deploy on an untrusted network.

Malformed, out-of-range, duplicate, stale, and oversized events are rejected or marked stale. There is no clock-dependent control or actuator. Sensor failure is not applicable: inputs are explicit human check-ins and can be mistaken. Always show provenance and timestamp; a ready check-in is not a safety inspection.

## Build and verification

Backend: `python -m pip install -r software/dashboard/requirements.txt`, then `python -m pytest`. Firmware requires Espressif ESP-IDF 5.x and target `esp32c6`; validate against the exact board before flashing. The mobile directory is explicitly a stub. ML smoke test: `python software/ml-pipeline/train_demo.py` (requires NumPy; deterministic synthetic data only). Hardware behavior, radio range, deployment TLS, and real-user usefulness have not been tested. This is an engineering prototype specification, not a production or safety-rated system.

Invented and maintained by jayis1.
