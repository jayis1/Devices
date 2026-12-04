# CrossSafe — school-zone crossing context

CrossSafe is a proposed, privacy-first system for helping a school or neighborhood steward understand when a marked crossing needs human attention. It combines two low-voltage curbside observation nodes and a site gateway. It reports anonymous directional passage counts, button-check events entered by staff, and node health; it does not detect people by identity, control traffic signals, certify a crossing, or replace a crossing guard. All sensor interpretations are advisory. A trained person must inspect conditions and follow local road-safety procedures.

## System contract

- Users: school facilities staff, crossing guards, and municipal maintenance staff.
- Goal: make time-banded crossing observations and equipment faults visible without video, audio, face recognition, license-plate collection, or individual tracking.
- Nodes: two curb-side count heads (one per approach), one gateway/display, and an optional staff check-in puck. Each count head reports only a 15-minute aggregate and diagnostic state.
- Link: encrypted Wi-Fi from nodes to the gateway on a managed local network; gateway buffers signed, bounded telemetry and publishes MQTT over TLS when configured. No cloud is required for local display or buffering.
- Safe behavior: no node actuates roadway equipment. Sensor disagreement, stale data, power loss, or gateway/network failure is displayed as UNKNOWN, never as an empty crossing or a safety clearance.

## Architecture and proposed hardware

| Unit | Proposed parts | Role / interfaces |
|---|---|---|
| Count head ×2 | ESP32-C3-MINI-1; two VL53L1X time-of-flight sensors on I²C; 5 V USB-C supply and 3.3 V regulator | Directional beam sequence produces coarse count increments; I²C sensors use separate XSHUT pins and sequential address setup. No images or raw ranging traces are retained. |
| Site gateway | Raspberry Pi Zero 2 W; 2.9-inch SPI e-paper display; USB-C 5 V supply | Local aggregation, MQTT bridge, health dashboard and bounded offline queue. |
| Staff puck (optional) | nRF52840 module; two sealed buttons; BLE 5 | Explicit inspection/check-in event; does not infer a person's presence. |

This is a design proposal, not a validated roadside product. Sensor coverage, weatherproofing, mounting, sunlight performance, electrical protection, radio range, and local legal requirements require field testing and professional review. Never mount equipment where it obstructs a path or creates a collision/strangulation hazard. Use SELV power only; no mains or traffic-signal connection.

## Data contract

A report contains `schema_version`, `node_id`, `boot_id`, monotonically increasing `sequence`, UTC `observed_at`, `window_seconds` (900), `count_a_to_b`, `count_b_to_a`, `sensor_health`, `battery_mv` (optional), and `quality` (`valid`, `degraded`, `unknown`). Counts are nonnegative integers; telemetry has a 2 KiB maximum. Duplicate `(node_id, boot_id, sequence)` values are discarded. Reports older than 30 minutes are shown stale, not current. Staff events have a separate event type and explicit actor-selected category; no free-text names are required.

## Failure behavior and privacy

- Missing, saturated, or contradictory sensors mark the whole interval degraded; do not estimate a count.
- Power loss is visible as missed heartbeat; gateway restarts preserve only a bounded queue of aggregate records.
- Offline records expire after 24 hours; stale data is never replayed as current.
- Local MQTT uses TLS and per-node credentials; keys are provisioned per device and excluded from source control. Rotate/revoke credentials when a node is removed.
- Collect aggregates only. Default retention is 30 days locally; site operators can export or delete records. Obtain site approval and post notice before deployment.
- No predictive score is used for safety decisions. The included ML baseline is an optional planning aid only and must not rank individual people or crossings as safe/unsafe.

## Build and verification status

Artifacts in this repository are an implementation scaffold and engineering proposal. They have not been fabricated, weather-tested, or validated for roadway use. The KiCad files are schematic source proposals, not fabrication-ready layouts. Verify component datasheets, pin mappings, enclosure ingress protection, EMC, and mounting before prototyping. Firmware host tests and backend tests are the only automated evidence; no target SDK or field equipment is assumed available.

## Layout

- `schematic/`: node-level connection diagrams and design notes.
- `firmware/`: portable C packet framing and count-head state machine.
- `hardware/bom/`: node BOMs with explicit alternatives.
- `software/dashboard/`: FastAPI ingestion and health endpoints.
- `software/ml-pipeline/`: synthetic-data baseline; no real-world performance claims.
- `software/mobile-app/`: React Native integration stub and screen contract.
- `docs/`: architecture, protocol and API details.
- `scripts/`: local smoke test.

## Local smoke test

Run `python3 -m unittest discover -s software/dashboard -v`. This checks schema validation and duplicate handling; it does not validate sensors, radio, or safety.