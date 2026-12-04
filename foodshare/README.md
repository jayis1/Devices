# FoodShare — community meal surplus coordination

A local-first system helping volunteer-run community meals route unserved, unopened shelf-stable portions to a designated share shelf before service closes. The system coordinates three low-voltage nodes: a gateway, a serving-table scale, and a share-shelf scale. It records only aggregate weight changes and explicit volunteer check-ins: no cameras, identities, recipient tracking, food-safety decisions, or automated donation claims. Staff inspect every item and follow local food-handling rules.

## Users and outcome

Volunteer coordinators need to know whether a share shelf has capacity and whether a meal-service batch has been explicitly offered. Goal: reduce avoidable edible surplus while preventing an uncertain sensor reading from being treated as an available meal. This is inventory context only, not a food safety system.

## System and data path

Serving scale (ESP32-C3 + 5 kg load cell/HX711) and shelf scale (ESP32-C3 + 20 kg load cell/HX711) send signed-by-transport, versioned JSON observations over Wi-Fi to a Raspberry Pi gateway. A physical volunteer button on the serving node marks a batch as offered; another button on the shelf node confirms a volunteer inspected/removed items. Gateway buffers events locally and publishes MQTT over TLS when configured; a small FastAPI service exposes status to the React Native client. ML script demonstrates a simple weight-change baseline on synthetic data only; it does not classify food or forecast safety.

```text
Load cell -> HX711 -> ESP32-C3 node -> local Wi-Fi -> Pi gateway -> MQTT/TLS -> FastAPI -> app
                         | explicit button                 | offline queue
```

### Nodes and design choices

| Node | Parts | Interfaces / behavior |
|---|---|---|
| Serving station | ESP32-C3-MINI-1, HX711, 5 kg bar load cell, IP-rated momentary button, USB 5 V supply + 3.3 V buck/LDO | HX711 DOUT/SCK GPIO4/5; button GPIO3 to ground with pull-up; button event requires 1.5 s debounce. |
| Shelf station | ESP32-C3-MINI-1, HX711, 20 kg single-point load cell, inspect button, USB 5 V | HX711 GPIO4/5; button GPIO3; reports weight delta, never item count. |
| Gateway | Raspberry Pi Zero 2 W, 16 GB microSD, 5 V USB supply | Local FastAPI/MQTT bridge; retains bounded 24 h event queue. |

Power: SELV USB 5 V only; sensors on regulated 3.3 V. No mains, heaters, or actuators. Load-cell capacity and mechanical mounting must be selected for the actual platform and overload protected. No enclosure or PCB has been fabricated; all dimensions, accuracy, calibration drift, Wi-Fi coverage, EMC, and load limits require bench/site validation. No regulatory, food-safety, or waste-reduction claims are made.

## Protocol

Schema v1 JSON, UTF-8, max 1024 bytes: `version`=1, `node_id` (1–32 chars), `boot_id` (random per boot), `sequence` uint32, `observed_at` RFC3339 UTC, `kind` (`weight` or `checkin`), optional `weight_g` signed integer, `quality` (`valid`, `degraded`, `unknown`). Weight values are relative calibrated grams, not food mass declarations. Check-in events contain only the selected fixed action. Duplicate `(node_id,boot_id,sequence)` tuples are ignored; reports older than 30 minutes are stale, not current. MQTT topic `foodshare/v1/sites/{site_id}/nodes/{node_id}/events`; provision unique per-node credentials and broker ACLs; TLS certificate validation required. No cloud command or actuation channel exists.

Offline nodes retain at most 256 records, expire after 24 hours, and mark delayed delivery. Gateway/API loss leaves local displays showing UNKNOWN; no stale measurement is promoted to current. Calibration invalidation, overload, sensor disconnect, and brownout set `quality=unknown`. Operators confirm every offered/removal event physically.

## Privacy and security

No personal data or raw sensor waveforms are stored. Retain aggregate event history 30 days by default; provide site deletion/export operationally. Local deployment is default. Production requires authenticated operator accounts, TLS, per-device provisioning/revocation, rate limits, persistent storage, audit controls, and security review. Do not commit credentials. Weights can still reveal broad activity patterns: restrict access and inform site users.

## Repository contents and status

- `schematic/`: node connection diagrams and explicitly provisional KiCad source.
- `firmware/`: portable C event validation/framing example, not target SDK firmware.
- `hardware/bom/`: node-specific BOMs and sourcing caveats.
- `software/dashboard/`: FastAPI reference service and tests.
- `software/ml-pipeline/`: reproducible synthetic weight-change demonstration.
- `software/mobile-app/`: React Native status-view stub.
- `docs/`: architecture, API and protocol contract.
- `scripts/`: local smoke test; no physical actuation.

This is an engineering prototype proposal. The KiCad artifacts are schematic sources, not PCB layouts. Hardware has not been built. Tests verify software logic only. See `docs/verification.md` for commands and actual validation limits.
