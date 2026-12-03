# AirQueue — anonymous shared-room ventilation context

Status: prototype reference design, not an indoor-air compliance or health product. AirQueue gives volunteer-run community rooms an understandable indication of whether stale-air context is improving during ordinary use. It addresses a small-room operation problem rather than personal exposure tracking, HVAC control, or shared-air health claims. Unlike AirShare (room CO₂ plus door context for maintenance), AirQueue provides an occupied-room feedback loop with a local display, remote room sensor, and manual operator check-in; no occupants are counted or identified.

## Intended use and limits

For libraries, study rooms, and volunteer meeting spaces. A wall display shows measured CO₂, temperature, humidity, freshness, and a simple configurable advisory band. A staff button records that a door/window was opened; the system observes whether readings later change. It never actuates HVAC/windows, estimates occupancy, diagnoses risk, or guarantees ventilation. CO₂ is a ventilation-context proxy, not a pathogen measurement. Configuration thresholds are operator-set and must follow applicable local guidance.

## Architecture

Three cooperating nodes: (1) room sentinel, ESP32-C3 module + SCD41 CO₂/T/RH sensor, samples every 10 seconds; (2) display/interaction hub, Raspberry Pi Zero 2 W + 2.9-inch e-paper and physical check-in button, relays cached readings and displays stale-data state; (3) gateway service on the Pi validates BLE reports, serves local FastAPI JSON, and optionally forwards MQTT/TLS to a self-hosted backend. The remote sentinel communicates using BLE advertisements; there are no commands to sensor nodes. Display control remains local and advisory.

```text
SCD41 -> ESP32-C3 --BLE versioned report--> Pi gateway -> local FastAPI -> optional MQTT/TLS
                                              |                 |
                                              +-> e-paper       +-> React Native read-only client
operator check-in button ---------------------> local event log
```

Cloud/internet/mobile failure does not interrupt local display. Gateway loss causes the display to show the last update age and then UNKNOWN. Sentinel loss is never represented as fresh data. No audio, camera, identity, device MAC, or occupancy sensing is used. Raw readings are retained locally for 24 hours; aggregate daily summaries may be retained 30 days only with site consent. Operators can clear all data.

## Hardware reference

Room Sentinel: ESP32-C3-MINI-1-N4, 3.3 V; Sensirion SCD41 (I²C, 3.3 V-compatible supply variant selected; verify exact breakout circuitry), SDA GPIO6, SCL GPIO7, sensor enable GPIO4, status LED GPIO8, service button GPIO9. 4.7 kΩ I²C pullups to 3.3 V if not present on module; 100 nF + 10 µF local decoupling. Power from certified 5 V USB supply through a 3.3 V regulator rated ≥500 mA; no battery design. Use manufacturer-recommended sensor clearance from heat sources and avoid sealed stagnant mounting. I²C address 0x62.

Hub: Raspberry Pi Zero 2 W, certified 5 V/2.5 A supply; e-paper SPI MOSI GPIO10, SCLK GPIO11, CS GPIO8, DC GPIO25, RESET GPIO27, BUSY GPIO24; button GPIO17 to ground with pull-up. Pin map is a software reference and must be checked against the exact board/header and display board. No mains switching. USB power only.

BLE report is broadcast, not authenticated; only use in a controlled prototype. Production needs authenticated enrollment, BLE privacy, signed updates, and TLS MQTT with per-site credentials. Do not expose the API to the public internet.

## Protocol and failure behavior

Application frame (little-endian): magic `AQ`, version u8=1, node_id u32, boot_id u32, seq u16, uptime_s u32, CO2_ppm u16, temp_centi_c i16, RH_centi_pct u16, flags u8, CRC-16/CCITT-FALSE u16. Reject malformed length, unknown version, CRC failure, values outside CO₂ 250–10,000 ppm, temperature −20..60 °C, RH 0..100%, duplicate/out-of-order sequence within boot. CRC is corruption detection, not security. Advertise every 10 s with randomized delay; repeat reports, no remote commands or actuator acknowledgements. Hub marks stale at 60 s and unknown at 5 min. Reboot changes boot_id. Sensor error, invalid readings, BLE loss, or gateway restart yields UNKNOWN, never a fabricated safe/good status. Button events are local, timestamped with monotonic time and explicitly not interpreted as verified ventilation.

## BOM (prototype selection)

| Node | Part | Qty | Notes |
|---|---|---:|---|
| Sentinel | ESP32-C3-MINI-1-N4 | 1 | BLE MCU module |
| Sentinel | SCD41-D-R2 | 1 | CO₂/T/RH sensor; verify procurement revision and supply requirements |
| Sentinel | 4.7 kΩ resistor | 2 | I²C pullups if breakout lacks them |
| Sentinel | 100 nF ceramic capacitor | 1 | Local bypass |
| Sentinel | 10 µF ceramic capacitor | 1 | Local bulk bypass |
| Sentinel | 5 V USB supply + 3.3 V regulator module | 1 each | Certified supply; regulator ≥500 mA |
| Hub | Raspberry Pi Zero 2 W | 1 | BLE and local service |
| Hub | 2.9-inch SPI e-paper module | 1 | Exact controller depends on module; adapt pin map |
| Hub | momentary normally-open button | 1 | Explicit operator event |
| Hub | certified 5 V/2.5 A USB supply | 1 | Hub power |

BOM is not a purchase-ready or safety-validated list. Confirm module revisions, pinout, decoupling, regulator thermal behavior, sensor siting, display controller, enclosure, and local electrical requirements before assembly. Estimated cost and power are deliberately omitted until exact vendor modules are selected and measured.

## Software and deliverable status

`firmware/` includes a portable C frame parser/validator and illustrative node sampling skeleton; hardware SDK, SCD41 driver integration, BLE advertisement encoding and calibration remain to be implemented. `software/dashboard/` is an in-memory FastAPI read-only service; it is not yet a BLE collector or MQTT bridge. `software/ml-pipeline/` is a deterministic synthetic-data smoke-test baseline only, not a trained or validated model. `software/mobile-app/` documents the read-only interface contract, not a built application. `schematic/` contains explicit connection records, not native KiCad or fabrication files. Run `scripts/check.sh` for host protocol tests and Python syntax validation.

## Assembly and validation checklist

Use SELV USB supplies only. Verify SCD41 supply and logic voltage from the exact selected board documentation; never assume bare sensor pin tolerance from a breakout label. Check I²C pullups, polarity, and idle levels before connecting the MCU. Bench-test sensor values against a reference instrument, temperature self-heating and recovery after forced ventilation. Validate BLE packet length/CRC, stale transitions, reboot/sequence handling, invalid sensor states, display refresh and power interruption. Test local operation with internet disconnected. No field deployment until electrical, enclosure, accessibility, privacy, and site-operator review is complete. No physical or regulatory validation is claimed.
