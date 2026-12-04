# ThreadCycle — Community Textile Reuse Intake

Status: design prototype; not yet physically built or validated. ThreadCycle helps volunteer-run clothing exchanges and textile-reuse sites route donated textiles to repair, direct reuse, material recovery, or a clearly marked human-review pile. It reduces sorting friction and makes site capacity visible without identifying donors or recipients.

## User workflow
A volunteer places one item on the low-voltage intake scale, selects a condition/action on the physical button pad, and confirms the destination. The intake station records only the selected category and mass band. Bin nodes report approximate fullness; the gateway presents a local, stale-aware queue and can synchronize summaries when internet returns. Staff make every disposition decision. No camera, donor identity, automated garment diagnosis, or public-facing item-level record is used.

## System architecture
Three cooperating hardware units: (1) ESP32-C6 gateway with local Wi-Fi and Sub-GHz radio, local queue/API and MQTT uplink; (2) ESP32-C6 intake station with load cell, HX711, and explicit volunteer buttons; (3) two ESP32-C6 bin nodes with VL53L0X time-of-flight distance sensing and door switch. Intake and bin nodes use a versioned, bounded CBOR-like JSON v1 envelope over authenticated ESP-NOW peer links in this prototype; production pairing must add per-device keys and message authentication. Gateway-to-service uses TLS MQTT. The radio is local-site only; no internet is required to record or review local events.

```text
[Scale + buttons] -- ESP-NOW --> [Gateway / local queue] -- TLS MQTT --> [FastAPI]
[Bin level + door] -- ESP-NOW --> [Local API] <-- HTTPS --> [React Native stub]
```

### Parts and electrical contract
All nodes: ESP32-C6-WROOM-1-N8 (3.3 V logic, USB-C 5 V input with 3.3 V regulator), 100 nF local decoupling, 10 µF bulk, reset/boot access, 2.4 GHz antenna keepout. Intake: 5 kg single-point load cell + HX711 module (2.7–5.5 V supply; data/clock at GPIO4/5; load cell excitation 3.3 V), three normally-open buttons to GPIO6/7/8 with internal pullups. Bin node: VL53L0X on I²C GPIO6/7 (3.3 V breakout, address 0x29), door reed switch to GPIO4. Gateway: status LED GPIO2, USB serial console; Wi-Fi/MQTT. Pin assignments are prototype-level; verify the selected module variant and board strapping before fabrication.

Power: USB 5 V, 1 A supply per node; no batteries or mains switching. Intake sensor operation is inhibited during tare/calibration fault. Bin distance is a relative fullness estimate, not a safety or load rating. Keep all electronics out of contact with textiles and liquids.

## Firmware and protocol
`firmware/common/protocol.h` defines the common packet envelope and bounds; node examples are platform-neutral C reference firmware (board I/O adapters remain to be implemented). Packets carry `schema`, `node_id`, `boot_id`, `seq`, UTC-or-null timestamp, `kind`, and bounded `payload`. Gateway rejects unknown schemas, invalid ranges, oversized payloads, and duplicate `(node_id,boot_id,seq)` tuples. Stale bin readings are displayed as unknown, never as empty. Queue append is local-first; MQTT retries are idempotent by event ID. Commands are not remotely actuated.

## Software
- `software/dashboard/`: FastAPI API with in-memory prototype storage, schema/range checks, health and summary endpoints. MQTT adapter boundary is explicit; production broker persistence/authentication is not implemented.
- `software/ml-pipeline/`: offline baseline for forecasting aggregate bin-fullness time from synthetic data only. It is advisory and not trained on real-site data; no model accuracy claim.
- `software/mobile-app/`: React Native integration stub describing the summary API and offline/stale states; not a built application.

## Safety, privacy, and security
This is an operational aid, not a textile-quality, fire, hygiene, or recycling-compliance assessment. Volunteers inspect items and follow site policy. Use only SELV USB power. No personal data is collected; retain event summaries only as needed by the site and provide a local deletion/export path before deployment. Prototype peer links are not secure against a hostile radio environment. Do not expose the prototype API to the public internet. Production requires individual device credentials, authenticated radio messages, broker ACLs, secure provisioning/update, durable storage, and a privacy review.

## Build and verification
Run `python -m unittest discover -s software/dashboard -p 'test_*.py'`. Firmware needs ESP-IDF and hardware adapter implementation before it can build; CAD is represented by pin/net documentation, not fabrication-ready KiCad files. No physical hardware, radio range, EMC, calibration repeatability, or security testing has been performed. BOMs in `hardware/bom/` are prototype estimates; verify orderable variants and quantities before purchase.

## Repository map
See `docs/architecture.md`, `docs/protocol.md`, per-node BOMs, C reference code, FastAPI prototype, synthetic-data baseline, mobile stub, and `scripts/calibrate_scale.py`.

Invented and maintained by jayis1.
