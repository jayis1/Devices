# CivicBoard

CivicBoard is a low-cost, local-first system for keeping community notice boards legible, current, and accessible. It helps library, clinic, and neighborhood-center staff find faded or outdated notices and verify that large-print and translated versions are present. It does not publish notices, infer who reads them, or make eligibility or safety decisions.

## Prototype status

This repository is a reference prototype specification, not a certified product. The KiCad directories contain connection-level design notes rather than validated KiCad projects. Firmware is portable C demonstrating message parsing and node behavior; target builds, RF performance, EMC, weatherproofing, and physical safety have not been independently validated. ML uses synthetic fixtures only and has no field-performance claims. The mobile app is an explicitly minimal API client stub.

## System and workflow

Three hardware roles coordinate through the site hub: (1) a notice-frame sensor on each board reports door-open events, ambient lux, and locally entered notice IDs/review dates; (2) a staff check-in puck provides explicit “reviewed / needs attention” events without identity; and (3) the gateway timestamps events, holds them locally, and serves an optional site dashboard. Staff can manually record whether large-print and language variants are available. The system never photographs posters or records audio/video.

Frame and puck nodes use BLE 5 advertisements to the ESP32-S3 gateway. Gateway-to-service uses MQTT over TLS with per-device credentials, and the app accesses a FastAPI service over HTTPS. On loss of internet, the gateway keeps a bounded local queue and the physical review workflow remains usable. Stale data is shown as unknown, never as current.

## Hardware

| Node | SoC / main parts | Power and links |
|---|---|---|
| Gateway | ESP32-S3-WROOM-1-N8, W5500 Ethernet option, 1.54-inch SPI e-paper, DS3231 RTC | USB-C 5 V SELV; BLE 5; Ethernet/Wi-Fi |
| Frame sensor | nRF52840 module, VEML7700 lux sensor, reed switch, 2×AA NiMH | BLE 5; local button for anonymous notice check-in |
| Staff puck | nRF52840 module, two buttons, status LED | 2×AA NiMH; BLE 5 |

BOM CSVs are in `hardware/bom/`. Designs use 3.3 V logic; sensor I²C pullups connect to 3.3 V. No mains wiring or actuators are present. Battery protection and enclosure design require review before fabrication.

## Firmware and protocol

Node C reference sources are under `firmware/`; shared encoding rules are in `firmware/common/protocol.h`. BLE payloads are bounded to 31 bytes, versioned, and carry a node role, sequence, event kind, and coarse values. Gateway MQTT JSON schema and topic policy are specified in `docs/protocol.md`. BLE advertisements are not confidential; production deployments must provision unique keys and authenticate gateway-to-cloud TLS. Do not treat CRC as authentication.

## Software

- `software/dashboard/`: FastAPI ingestion/status API, with an in-memory prototype store. Production must add persistent storage, user authentication/authorization, MQTT ACLs, TLS, retention controls, and audit logging.
- `software/ml-pipeline/`: synthetic-data baseline that flags overdue review events. Deterministic rules are the default; ML is optional and cannot suppress a staff review.
- `software/mobile-app/`: React Native stub displaying a site status through the API. No credentials are embedded.
- `scripts/`: local test and deployment examples; deployment is not performed by this repository.

## Build and verification

Python API: `cd software/dashboard && python -m pytest -q`. ML fixture: `python software/ml-pipeline/train_baseline.py --output /tmp/civicboard-model.json`. Firmware currently has no target SDK build definition; compile portable protocol unit tests with the documented host command in `firmware/README.md`. Schematics require conversion to KiCad and ERC review before manufacture.

## Privacy, reliability, and limitations

No cameras, microphones, face/occupant detection, location tracking, or reader analytics. Use anonymous board/site identifiers and avoid storing personally identifying notice content. Configure retention locally; delete event history on request. Gateway time is synchronized when online; after reboot without trusted time, timestamps are marked uncertain. Duplicate events are idempotent by node ID and sequence; sequence resets require a new boot counter in production. Queue overflow drops oldest telemetry and raises a visible health warning. Display and app show stale/unknown state after 24 hours without fresh evidence. Human inspection remains authoritative.

## Layout

See `docs/architecture.md`, `docs/api.md`, and `docs/protocol.md` for interface contracts and failure behavior. Authorship: jayis1.
