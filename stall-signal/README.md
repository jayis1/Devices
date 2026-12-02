# StallSignal — shared restroom availability and supply context

Status: engineering prototype specification. Not a sanitation, accessibility, occupancy-safety, or building-code certification system. jayis1 is the author. StallSignal helps a visitor avoid trying multiple occupied stalls and lets staff spot supply and maintenance needs at shared public restrooms. Unlike restroom supply readiness (AEDReady/CivicRest) this combines stall-level temporary availability with user-confirmed supply observations. It uses no camera, microphone, face/phone identifier, or visitor counter. Sites must provide a non-digital way to request assistance and keep accessible paths and fixtures compliant.

## System

Four cooperating roles: a Raspberry Pi Zero 2 W site gateway (BLE/Wi-Fi, local status web page and optional outbound MQTT); ESP32-C3 stall nodes reading a magnetic door-position contact and a local staff-service button; an ESP32-C3 supply node using switch inputs from dispensers and a staff check-in button; and the staff React Native client. User-facing display exposes only aggregate free/occupied/unknown counts, never stall identities or duration. Staff view can see a node's service flag. No lock, door actuator, or emergency inference exists. Staff acknowledge/clear faults physically; remote clients cannot mark a stall sanitized.

Stall latch/contact only indicates door position, not whether a stall is usable or occupied. A contact transition yields a short-lived "in use" estimate, expires to unknown after 20 minutes, and may be overridden only by an explicit local staff check-in. The public display uses “availability uncertain” if reports are stale. A simple deterministic state machine is the production fallback; ML is exploratory and never decides availability.

## Hardware and interfaces

Stall Node: ESP32-C3-MINI-1-N4, normally-closed magnetic contact wired to GPIO4 with internal pull-up, service button GPIO5, status LED GPIO6, BLE 5 advertisement/status connection. Battery-powered 1S protected pack with 3.3 V regulator; no charging while installed. Use strain relief, tamper-evident removable housing outside the wet zone; contact and enclosure require site-specific cleaning compatibility review. Supply Node: same module, four dry-contact inputs GPIO2/3/4/5 and staff button GPIO6; mount outside dispensers' splash zones. Gateway: Pi Zero 2 W and certified 5 V USB supply; outbound TLS MQTT only when enabled. No mains wiring.

Shared event: UTF-8 JSON, max 256 bytes: `{"v":1,"id":"st-01","seq":42,"kind":"stall","door":"closed","service":false,"uptime_s":1200}`. Supply values are bounded `low|ok|unknown`; timestamps are assigned by gateway receipt, not trusted node wall clocks. Node IDs are site-provisioned. Duplicate sequence per current boot is ignored; gateway marks reports stale after 180 s and never treats missing data as free. BLE pairing is physical-button initiated; prototype does not implement application-layer authentication, so do not deploy on an untrusted site. Production needs unique per-node credentials, encrypted authenticated transport, secure provisioning and key revocation.

## Prototype BOMs

CSV files in `hardware/bom/` enumerate gateway, stall node, and supply node parts. Quantities are per node; alternatives/footprint selection and battery runtime remain prototype assumptions. Power is 3.3 V logic; input contacts must be dry-contact only and protected against ESD at cable entry. No regulator thermal, battery-life, radio range, or enclosure tests have been performed. Use certified USB supply, protected cells from a traceable source, and current-limited bench power during bring-up.

## Software and validation

`firmware/common` contains a bounded JSON-field contract example and host tests. Node files are portable C state-machine examples, not ESP-IDF firmware images: GPIO, BLE, NVS, and sensor drivers are integration work. `software/dashboard` is a FastAPI prototype with local in-memory state and optional MQTT publishing; configure no broker by default. `software/ml-pipeline` trains a baseline only on explicitly supplied CSV, and has no included real data or trained model. `software/mobile-app` describes the staff/public API contract and is a stub. Run `scripts/check.sh` for host C tests, Python unit tests, and source checks. Native KiCad schematics and PCB layout are not supplied: pin-level records under `schematic/` are not fabrication data.

## Failure behavior and privacy

Internet or MQTT outage: gateway keeps latest state locally; no remote command path. Gateway restart: nodes continue sensing and re-report; statuses begin unknown until fresh reports arrive. Contact stuck, damaged cable, bad battery, radio interference, duplicate/out-of-order packet, or sensor disconnection: affected node becomes unknown and staff are prompted to inspect. Supply switch is a rough stock cue only; staff must verify. Node data is short-lived; do not retain individual event timestamps beyond operational diagnostics. Do not use report duration to infer a person or behavior. ML cannot make cleaning, access, or safety decisions.

Readiness: concept + software prototype; host validation only after running the supplied checks. No target firmware build, native CAD/DRC, bench test, accessibility evaluation, regulatory assessment, or field trial is claimed. See `docs/architecture.md`, `docs/protocol.md`, and `docs/api.md`.
