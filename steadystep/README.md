# SteadyStep — shared stairway lighting and condition context

Status: engineering prototype specification. Not a building-code product, fall-prevention device, or substitute for compliant permanent lighting, handrails, and inspection. No actuator is connected to mains wiring.

SteadyStep helps residents and caretakers notice when a shared stairwell's low-voltage night-lighting path is unavailable and whether the route's illumination context changed. Unlike StepWise (manual household route check-ins), GlowRoute (outdoor walkway light reporting), and CivicRest/other public-facility readiness systems, it focuses on stairwell-local illumination continuity: battery-backed low-voltage markers, a landing sensor, and a gateway with a locally cached status. It never asserts that stairs are safe or that a person is present.

## System and measurable design targets

Three cooperating nodes: (1) a gateway aggregates dated status and serves a local dashboard; (2) landing sentinel samples ambient illuminance and its own supply; (3) two or more marker nodes report battery and lamp self-test state. Each marker is an independent, low-voltage, constant-current LED night light with a physical disable switch. The sentinel and markers send signed, versioned status datagrams over BLE to the gateway. The gateway publishes status over authenticated MQTT when configured; Internet is optional. Target BLE range is one floor/10 m indoors (site survey required), status update within 60 seconds, 72-hour minimum sentinel backup at 1 report/min (battery capacity to be validated), and under USD 180 prototype BOM excluding enclosure, labor, and installation. Targets are design goals, not measured results.

On gateway or network loss, markers continue their local lighting function, preserve a clear fault LED pattern, and do not depend on cloud commands. Failed light self-test, low battery, or stale report is shown as unknown/fault—not “safe.” No emergency calls, person detection, automated door/egress control, or safety decision is provided. BLE pairing uses per-device provisioning; production deployment requires secure boot, protected unique keys, TLS MQTT, access controls, and qualified installation.

## Hardware and interfaces

- Gateway: Raspberry Pi Zero 2 W, USB-C 5 V supply/UPS HAT (optional), BLE 5, Wi-Fi. USB serial console; MQTT TLS outbound only. Local SQLite queue; no microphone/camera.
- Landing Sentinel: ESP32-C3-MINI-1 (3.3 V), VEML7700 ambient light sensor at I²C 0x10, MAX17048 fuel gauge at 0x36; 1-cell protected Li-ion plus 3.3 V regulator. GPIO8 SDA, GPIO9 SCL; GPIO3 battery ADC; GPIO4 status LED; GPIO5 pairing button. Sensor failure reports invalid, never a zero-lux reading.
- Marker: ESP32-C3-MINI-1, TPS61165 LED driver, 3.7 V protected Li-ion pack, white LED module, physical slide switch and local self-test photodiode (OPT101). I²C not used; GPIO2 driver enable, GPIO3 photodiode ADC, GPIO4 fault LED, GPIO5 button. LED current limited by driver configuration; firmware cannot increase it above hardware resistor-set limit. Low-voltage only.

Shared application payload is UTF-8 JSON, maximum 256 bytes: `{"v":1,"id":"<provisioned-id>","seq":123,"kind":"marker","uptime_s":900,"battery_mv":3900,"lamp_ok":true}`. Sentinel messages use `lux_milli` and `sensor_ok`; fields are finite, bounded, and node-kind-specific. BLE GATT service UUID `6f8a0001-4f4d-4c53-9a2c-535445414459`; write-with-response for provisioned configuration, notify for status. Sequence numbers are monotonic within a boot; `uptime_s` distinguishes reboot. Duplicate or malformed messages are dropped. Gateway marks a node stale after 180 seconds. This prototype schema is not an authenticated wire protocol; BLE link encryption and production key lifecycle remain implementation requirements.

## Power and prototype BOM

| Node | Part | Qty | Notes |
|---|---|---:|---|
| Gateway | Raspberry Pi Zero 2 W | 1 | Wi-Fi/BLE gateway |
| Gateway | 5 V USB-C supply, 3 A | 1 | Certified supply; UPS optional |
| Sentinel | ESP32-C3-MINI-1-N4 | 1 | Espressif module, 3.3 V |
| Sentinel | VEML7700-TT | 1 | Ambient lux, I²C |
| Sentinel | MAX17048G+T10 | 1 | Cell gauge |
| Sentinel | protected 1S 3000 mAh Li-ion pack | 1 | Verify protection and cell sourcing |
| Sentinel | 3.3 V regulator, AP2112K-3.3TRG1 | 1 | 600 mA rated; peak budget/prototype validation required |
| Marker | ESP32-C3-MINI-1-N4 | 1 | Status BLE |
| Marker | TPS61165DRVR | 1 | Boost LED driver; verify layout and current set |
| Marker | OPT101P | 1 | Optical self-test, shield from ambient light |
| Marker | protected 1S 5000 mAh Li-ion pack | 1 | Prototype capacity assumption; not certified runtime |
| Marker | white LED module, <=350 mA | 1 | Select thermal-rated module after optical test |

Power estimates are unvalidated: sentinel average target <10 mA at 3.7 V (roughly 12.5 days at 3000 mAh ideal, derate to 6 days); marker LED operation dominates and runtime depends on brightness/duty cycle. The system reports voltage and never promises runtime from voltage alone. Validate peak current, regulator thermal behavior, enclosure temperature, cell protection, brownout recovery, and light coverage experimentally. Provide a wired 5 V service option for installed markers if battery runtime is insufficient.

## Firmware, backend, ML, and app

This repository includes a shared bounded C parser and node sampling-loop examples; they are portable host-testable prototypes, not vendor-SDK firmware images. Build/test with `gcc -std=c11 -Wall -Wextra -Werror -Ifirmware/common firmware/common/test_protocol.c -o /tmp/steadystep-test && /tmp/steadystep-test`. Target GPIO, BLE security, sensor drivers, and power measurements remain to be implemented and hardware-verified.

FastAPI accepts validated node status at `POST /api/v1/status`, maintains latest state in memory, and publishes to MQTT only when broker configuration is supplied. ML is a reproducible baseline scaffold for detecting unusual illumination trends; no training data or trained model is included. The React Native app is an API-contract stub, not a released application. See `docs/` for the protocol, failure modes, and deployment boundaries.

## Assembly and validation limits

The schematics are pin-level design records, not native KiCad schematic files or fabrication data. Do not fabricate from them. BOMs identify proposed parts, but footprints, availability, antenna placement, optical geometry, battery charging/protection, EMC, regulatory compliance, and all runtime targets require engineering review and bench validation. Use fused/current-limited low-voltage supplies during prototyping; do not connect to building wiring. Deployment must preserve existing compliant stair lighting and egress.
