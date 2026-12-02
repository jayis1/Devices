# SunShare — community solar charging readiness

Status: prototype reference design only. SunShare helps volunteer-run outdoor sites (parks, markets, temporary events) know whether shared low-voltage USB charging bays and their solar supply are available. It observes availability and charging-system context; it does not track users, control battery charging, certify electrical safety, or promise that a phone will charge. Distinct from ChargeShare (fixed shared USB bays) and CivicCharge (public outlets): SunShare is a portable, solar-powered event kit with separate generation, bay-load, and site-gateway observations.

## System

Three intended cooperating low-voltage nodes: (1) ESP32-C3 solar observer samples panel/battery voltage through high-impedance dividers; it never alters charging. (2) ESP32-C3 bay observer detects two 5 V USB VBUS-present signals through optocouplers; it cannot infer a connected user/device or delivered current, and cannot switch outputs. (3) Raspberry Pi Zero 2 W site gateway is the intended BLE collector; BLE collection/display integration is not implemented. USB outlets and charge controller are separately certified commercial modules; prototype never exposes battery cells or mains.

Data path: voltage/battery context and binary output observations → versioned BLE payload → gateway validation/freshness → FastAPI read-only status → optional future MQTT/TLS export → React Native status client. The current backend does not yet bridge BLE or publish MQTT. Internet loss does not interrupt local collection. Gateway loss leaves the commercial charge system untouched; nodes continue periodic advertisements. Stale/invalid values display unknown. No user identity, device MAC collection, camera, or charging-session history.

## Hardware and interfaces

Solar observer: ESP32-C3-MINI-1-N4 module, 3.3 V; ADC GPIO0 samples panel through 100 kΩ/10 kΩ divider (factor 11; 3.3 V ADC ceiling implies panel ≤36.3 V; add external TVS/current limiting and validate ADC range); GPIO4 samples battery through 100 kΩ/100 kΩ divider (≤6.6 V); GPIO8 status LED; GPIO9 service button. Use a protected 5 V USB supply for the MCU, not the monitored battery. Input grounds share only at the SELV measurement reference. Solar charge controller remains independent.

Bay observer: ESP32-C3-MINI-1-N4, 3.3 V; two optocoupler inputs sense 5 V USB VBUS presence through 1 kΩ LED resistors (GPIO4/GPIO5 pull-ups); GPIO8 status LED, GPIO9 button. Inputs indicate port voltage only, not delivered current or user presence. Commercial fused 5 V USB module provides output and protection; observer is electrically isolated and cannot control it.

Gateway: Raspberry Pi Zero 2 W, certified 5 V/2.5 A supply, BLE + Wi-Fi; local-only bind by default. Gateway does not control hardware. Two ESP nodes advertise manufacturer data with application payload ≤64 bytes; BLE advertisement integrity is not authentication. Production deployments require per-device provisioning and authenticated BLE, TLS MQTT, firewalling, and protected credentials.

## Protocol

Little-endian binary frame: magic `SS` (2 bytes), version u8 (=1), kind u8 (1 solar, 2 bay), node_id u32, boot_id u32, sequence u16, uptime_s u32, payload_len u8, payload, CRC-16/CCITT-FALSE u16 over all preceding bytes. Solar payload: panel_mV u16, battery_mV u16, controller_state u8 (0 unknown/1 charging/2 idle/3 fault). Bay payload: vbus_bits u8 (bit0/bit1). Maximum solar frame is 26 bytes. Reject wrong magic/version/kind/length/CRC, unknown ID, out-of-range voltages, and duplicate or older sequence within a boot. CRC detects accidental corruption only; it is not authentication. Gateway marks stale after 180 s; reboot changes boot_id and resets sequence. Retries are advertisement repetition every 15 s with randomized 0–3 s delay; no remote commands or acknowledgements.

## Safety and power

All prototype circuits are SELV and low voltage. Never connect MCU GPIO directly to a panel, battery, mains, or USB data pins. Divider values and ADC tolerances require bench calibration; add correctly rated input protection and verify dissipation/transients before connection. Commercial charge controller must independently provide battery chemistry profile, overcurrent/overtemperature protection, and cell protection. No custom battery pack or charger is specified. Observer fault, gateway loss, cloud loss, or app absence cannot affect charging. Keep the system weather-protected; no outdoor installation until enclosure, condensation, UV, ingress, and electrical review are complete.

## Prototype BOM

| Node | Part | Qty | Notes |
|---|---|---:|---|
| Solar observer | ESP32-C3-MINI-1-N4 module | 1 | BLE MCU, 3.3 V |
| Solar observer | 100 kΩ 1% resistors | 3 | Divider network; verify ADC loading |
| Solar observer | 10 kΩ 1% resistor | 1 | Panel divider |
| Solar observer | TVS diode, selected for panel max | 1 | Selection depends on actual panel/controller |
| Bay observer | ESP32-C3-MINI-1-N4 module | 1 | BLE MCU |
| Bay observer | PC817C optocoupler | 2 | VBUS presence only; validate CTR and isolation layout |
| Bay observer | 1 kΩ resistor | 2 | Input LED current limiting, nominal ~4 mA at 5 V |
| Site | Certified commercial solar charge controller + protected battery | 1 | Select as matched system; not designed here |
| Site | Fused certified 5 V USB output module | 1 | Independent power subsystem |
| Gateway | Raspberry Pi Zero 2 W | 1 | Local BLE/Wi-Fi service |
| Gateway | Certified 5 V/2.5 A supply | 1 | Gateway power |

BOM is a prototype selection list, not a purchasing or electrical validation. Confirm exact module revision, optocoupler isolation spacing, panel open-circuit voltage, divider input protection, battery chemistry, fuse and wire ratings, and enclosure before any field use.

## Repository contents and verification status

`firmware/common` contains host-testable C frame validation; node examples are sampling-loop placeholders in C and require board SDK, ADC calibration, BLE integration, and bench validation. `software/dashboard` is a FastAPI in-memory status service with validated node kinds; it does not yet bridge BLE or MQTT. `software/ml-pipeline` runs a synthetic-data baseline solely as pipeline smoke test; there is no trained model or real-world performance claim. `software/mobile-app` is an interface stub. `schematic/` contains pin-level connection records, not native KiCad or fabrication files. Run `scripts/check.sh` for portable protocol tests and Python syntax checks.

## Privacy and operations

Only site/node identifiers, electrical context, and output voltage-presence bits are collected. Do not retain client MAC addresses or infer who used a port. Use random provisioned node identifiers; retain latest status locally and expire it after 24 hours. MQTT is opt-in and must use TLS and unique credentials; never expose the development API publicly. Volunteer operators inspect and service the kit; measurements are contextual observations, not safety certification or availability guarantees.
