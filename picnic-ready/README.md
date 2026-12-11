# PicnicReady — shared picnic-site readiness

PicnicReady helps parks stewards and visitors understand whether a shared picnic site has a recent human check-in for table condition, nearby step-free approach, and basic site supplies. The intended result is a useful, freshness-aware maintenance note—not a claim that a site is accessible, clean, safe, or available. Unlike park equipment inspection systems, it focuses on table-specific amenity readiness and explicit steward observations; it never scores people or tracks visitors.

## System and use

Three low-voltage nodes cooperate with a local site hub:

- Site gateway: Raspberry Pi 4 Model B (2 GB), Mosquitto, FastAPI and SQLite. A local Wi-Fi network is sufficient; internet is not required for local status.
- Table check-in node: ESP32-C6-DevKitC-1, two tactile buttons ("checked" / "needs attention"), status LED. Mounted in a weather-protected enclosure near a table; reports only explicit volunteer check-ins.
- Approach check-in node: ESP32-C6-DevKitC-1 with the same button/LED interface, placed at the approach to record a staff-observed clear / needs-attention state. It does not measure slope or certify step-free access.

Nodes publish versioned JSON observations over local Wi-Fi MQTT QoS 1. Gateway timestamps receipt, validates node identity and enumerated state, deduplicates event IDs, and marks old observations stale. The display is advisory and must show the observation time and human-entered nature of the data. A volunteer should inspect and resolve reported conditions using normal park procedures.

## Electrical reference

Both battery-free nodes use regulated 5 V USB input to the dev board's 5 V input. Button GPIO 9 is active-low to ground with internal pull-up; status LED GPIO 8 drives through 1 kΩ to ground. Programming/debug uses the board USB-UART interface. No outdoor mains wiring, actuators, sensors, or battery charging are included. Verify the exact board revision, GPIO availability, USB supply, enclosure ingress protection and condensation management before a field trial. The schematic folder contains connection-reference documents rather than native KiCad files; BOMs are prototype estimates, not procurement guarantees.

## Data, safety, and privacy

Payloads contain installation pseudonym, node ID, enum state, sequence, UTC observation time and schema version. No names, images, audio, precise visitor counts, location trails, or free-text reports are collected. Retention and deletion must be configured by the operator before deployment. Broker credentials, TLS, per-device ACLs and secure provisioning are required for an actual installation but are not implemented in this prototype; isolate the test network and never expose the unauthenticated reference service publicly. Loss of network or power produces a stale/unknown display, never an implied "ready" state. This is not an accessibility audit or safety inspection.

## Repository contents and status

- `firmware/`: C GPIO reference and shared event encode/decode library; Wi-Fi/MQTT transport is not implemented.
- `hardware/bom/`: per-node prototype BOMs.
- `schematic/`: pin/wiring reference notes, not KiCad projects or fabrication-ready schematics.
- `software/dashboard/`: FastAPI local event ingestion and current-status API with input checks and idempotent event handling.
- `software/ml-pipeline/`: synthetic-data demonstration of stale-observation detection only; not a readiness predictor.
- `software/mobile-app/`: React Native UI stub; no pairing, push, or production build is claimed.
- `docs/`: architecture, protocol and API contracts.
- `scripts/`: local deployment helper; not a hardened public deployment.

## Run and validate

From this directory, install `software/dashboard/requirements.txt` in an isolated Python environment and run `python -m pytest software/dashboard`. Firmware requires ESP-IDF and has not been compiled here. No hardware installation, weather exposure, RF range, ingress protection, mobile app build, MQTT integration, or field usability has been validated. Before any pilot, test stale status through gateway restart and network loss, inspect every reported site manually, confirm consent/signage and operator retention policy, and review enclosure mounting with the local parks authority.

Invented and maintained by jayis1.
