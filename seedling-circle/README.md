# SeedlingCircle — community seedling exchange coordination

SeedlingCircle helps neighborhood plant swaps and community gardens coordinate seedling availability without tracking who takes plants. Three low-voltage nodes record tray weight changes, volunteer-declared plant batch details, and outdoor context; a local gateway presents stock-change and care-context cards. It is not a plant-health diagnosis, species identifier, automated watering system, or guarantee that a seedling is viable.

## Why it is distinct
Unlike SeedShare (packet storage/inventory), PollinatorPatch (garden bed observations), and NeighborNest (shared indoor plant care), this prototype coordinates live seedling trays at a staffed community exchange: batch-level labels, relative tray-weight context, and explicit volunteer check-in/removal events. No individual recipient identity or per-plant surveillance is recorded.

## System

- Tray Node: ESP32-C3-MINI-1, HX711 + platform load cell; relative tray mass and physical check-in button.
- Context Node: ESP32-C3-MINI-1, SHT31 temperature/RH, VEML7700 light sensor; ambient context only.
- Site Gateway: Raspberry Pi Zero 2 W local service; caches observations and serves the local API/UI.

Nodes use Wi-Fi with MQTT 5 over TLS when a broker is configured; on-site LAN operation is the expected prototype setup. Local events are buffered up to 256 records per node and expire after 24 hours. Offline operation does not turn an old observation into current stock. All handoffs and plant labels require volunteer confirmation. Power is certified SELV 5 V USB; sensors use 3.3 V. No mains, batteries, pumps, or actuators.

```text
Tray load cell -> HX711 -> ESP32-C3 --Wi-Fi/MQTT--> Pi gateway -> FastAPI -> React Native stub
Context sensors -> ESP32-C3 -----------/              | local SQLite/cache
Volunteer button -> explicit event                   + optional TLS MQTT
```

## Interface and electrical assumptions

Firmware examples are portable C event validators, not complete ESP-IDF applications. Target pins are design assignments and must be checked against the exact module revision and board before layout. HX711 DT/SCK GPIO4/5; button GPIO3 to ground with internal pull-up; SHT31 I²C SDA/SCL GPIO6/7; VEML7700 shares that bus. I²C pull-ups 4.7 kΩ to 3.3 V; do not attach 5 V pull-ups. HX711 powered at 3.3 V. Leave USB/UART programming and reset accessible. Add local decoupling (100 nF + 10 µF per node) and strain relief; use load-cell mechanical overload stops. Sensor readings are relative and require calibration with known masses. Cable ESD, enclosure, RF range and EMC require validation.

## Protocol / privacy

JSON UTF-8 v1, max 1024 bytes: `version`, `node_id`, `boot_id`, `sequence` (uint32), `observed_at` (UTC RFC3339), `kind` (`tray_weight`, `handoff`, `ambient`), and optional typed measurements (`weight_g`, `temp_c`, `rh_pct`, `lux`). Invalid range or missing fields is rejected. Deduplicate `(node_id,boot_id,sequence)`; reports older than 30 minutes display as stale. Topic `seedlingcircle/v1/sites/{site}/nodes/{node}/events`; unique device credentials, broker ACL and TLS certificate validation required for deployment. No cloud is required and there are no remote command topics. Retain event history 30 days by default; no people, faces, audio, or recipient identity. Use authenticated local operators in deployment; the included reference app is a UI stub.

## Contents and validation status

- `schematic/`: connection-level design notes; not KiCad schematics or PCB layouts.
- `firmware/`: portable C validation and test vectors; target radio drivers are not implemented.
- `hardware/bom/`: candidate part lists, not live pricing or verified availability.
- `software/dashboard/`: local FastAPI reference API with tests; MQTT adapter is documented, not connected by default.
- `software/ml-pipeline/`: synthetic-data baseline for tray trend demonstration; not a plant diagnosis model.
- `software/mobile-app/`: React Native display stub.
- `docs/`: architecture, protocol and verification.

This is a prototype specification. No hardware, RF, electrical safety, plant viability, or field performance has been validated. Avoid claiming yield or waste reduction without a controlled field study.

## Local checks

From this directory run `python3 -m pytest software/dashboard/test_main.py -q`, `cc -std=c11 -Wall -Wextra -Werror firmware/common/event.c firmware/common/test_event.c -o /tmp/seedlingcircle-test && /tmp/seedlingcircle-test`, and `python3 software/ml-pipeline/train.py`. The training demo uses deterministic synthetic records only.
