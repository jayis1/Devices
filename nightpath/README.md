# NightPath — local household night wayfinding

Author: jayis1. Status: prototype design; host-tested software only. NightPath gives a household low-glare route lighting from bedroom to bathroom using local motion sensing, a coordinating hub, and addressable low-voltage markers. It addresses nighttime trips without cameras, microphones, cloud dependency, or room-level identity tracking. Unlike SteadyStep, which reports shared stairwell marker readiness, NightPath coordinates private-home route cues and ambient sensing; it makes no claim to prevent falls or certify a safe route.

## System

Three hardware roles cooperate: (1) hub/gateway, Raspberry Pi Zero 2 W, runs local policy, API and MQTT bridge; (2) doorway sentinel, ESP32-C6 module + LD2410C mmWave presence sensor, reports anonymous occupancy events; (3) route marker nodes, ESP32-C6 modules + dimmable 5 V LED strips, provide bounded low-level illumination. Hub and nodes use Wi-Fi locally; ESP-NOW discovery/provisioning is a future option, not part of this prototype. The gateway is the coordinator. LED nodes are SELV 5 V only; no mains switching.

```text
Doorway mmWave -> ESP32-C6 -- Wi-Fi/MQTT --> Pi hub (local policy + FastAPI)
                                                     | MQTT (local only)
                                              Route marker ESP32-C6 -> 5V LED
                                                     | React Native client (stub)
```

A sentinel event can request a named route only after local commissioning. The hub rejects stale/duplicate events and caps brightness and duration. No internet is required. If the hub or network is unavailable, marker outputs time out dark; a manual physical button on each marker enables a brief fixed low level. Users must keep normal lighting and clear paths available. NightPath is supplemental illumination, not an emergency system.

## Node engineering

| Node | Main components | Interfaces / power |
|---|---|---|
| Gateway | Raspberry Pi Zero 2 W, microSD, USB supply | Ethernet/Wi-Fi LAN; local Mosquitto and FastAPI; no cloud by default |
| Doorway sentinel | ESP32-C6-WROOM-1, LD2410C mmWave module, status LED | UART2 GPIO16 RX/GPIO17 TX at 3.3 V TTL (verify module variant); 5 V USB input, module regulator; Wi-Fi MQTT |
| Route marker | ESP32-C6-WROOM-1, 5 V addressable LED strip, N-MOSFET level interface, manual button | GPIO4 data through 74AHCT1G125; button GPIO5 active-low; regulated 5 V supply sized to strip, common ground; LED current limited by firmware and supply fuse |

Use certified development modules for prototype assembly. Every node has a USB programming/debug connection. Power supplies must be certified SELV adapters; select LED strip and wiring for actual length and inject power as required by its datasheet. No battery operation is specified. GPIO and sensor-module variants must be checked against the exact purchased hardware before assembly. No PCB, enclosure, photobiological assessment, EMC, or electrical safety review is complete. LED levels are user-configurable with conservative defaults, but installation must avoid glare and preserve access to ordinary switches.

## Protocol and safety

See `docs/PROTOCOL.md`, `docs/ARCHITECTURE.md`, and `docs/API.md`. MQTT topics are `nightpath/v1/{site}/events/{node}` and `nightpath/v1/{site}/commands/{node}`. JSON messages include schema version, node ID, boot ID, uint32 sequence, event time, kind and bounded fields; payloads are limited to 512 bytes. TLS, unique credentials and broker ACLs are required for any network beyond an isolated trusted LAN. Prototype Wi-Fi transport configuration is not production hardened. The hub deduplicates boot/sequence tuples, rejects events older than 10 seconds for actuation, and gives commands a maximum 30-second TTL. No retained command messages. Markers independently enforce maximum on-time (60 seconds), maximum configured brightness, and default-off on reboot. Manual local button is available even when hub is down.

Sensor uncertainty, loss, contradictory occupancy, broker outage or invalid commands must never increase brightness or keep lights on indefinitely. A stuck sensor is reported and ignored after freshness timeout. There is no remote unlock, door control, or safety-critical actuation.

## Cloud/edge, app, and ML

`software/dashboard/` contains a local FastAPI event/status API and tests. MQTT is optional and disabled unless explicitly configured; deployment uses a private broker with TLS and per-node credentials. `software/mobile-app/` is a React Native UI contract stub, not a launch-tested application. `software/ml-pipeline/` includes a synthetic-data training example for exploratory time-of-night event grouping only; ML does not control lights. Deterministic local rules are authoritative. Synthetic fixture results are not performance evidence.

## Privacy and maintenance

The mmWave module produces presence events only; no images or audio are collected. Do not retain raw radar frames. Local event retention should be limited to 7 days and configurable; provide deletion by removing the local database. No occupant identity, location history, or cloud account is required. Tell household members what is sensed and provide a disable switch. Inspect cable strain relief and LED temperatures periodically; replace damaged components with power disconnected.

## Contents and verification

- `schematic/`: node wiring diagrams and pin assignment notes, not KiCad fabrication schematics.
- `firmware/`: portable C protocol validation and bounded light-policy example; target SDK integration is not yet complete.
- `hardware/bom/`: node-level BOM CSVs.
- `software/dashboard/`: FastAPI service and tests.
- `software/ml-pipeline/`: synthetic-data demonstration only.
- `software/mobile-app/`: app contract stub.
- `scripts/`: local verification helper.
- `docs/`: architecture, protocol, API, and verification limits.

Run `python3 -m pytest -q nightpath/software/dashboard/test_app.py` from the repository root and `python3 nightpath/scripts/check_boms.py`. C protocol code can be checked with `cc -std=c11 -Wall -Wextra -Werror -Inightpath/firmware -c nightpath/firmware/common/protocol.c -o /tmp/nightpath-protocol.o`. Hardware, KiCad ERC, radio coexistence, sensor efficacy, and physical brightness/power checks remain unperformed. This is not a certified or production-ready fall-prevention system.
