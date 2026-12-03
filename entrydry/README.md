# EntryDry — shared-building entrance drying context

Authored by jayis1. Prototype specification; not a slip detector, safety system, or guarantee that a floor is dry. EntryDry helps facilities staff prioritize manual checks at busy entrances during wet weather. It is distinct from home clothing drying (AirDry), outdoor winter-route observations (FrostLine/SnowShare), and general site maintenance: this system reports localized mat moisture context, door activity, and staff-confirmed drying tasks inside shared entrances.

## User journey and architecture

A facility places two or more low-voltage Mat Nodes under/adjacent to removable entrance mats, a Door Context Node beside the entrance (reed switch only; no people counting), and a Site Gateway. A staff puck button records “checked”, “mat exchanged”, or “area drying”; it never asserts that the floor is safe. Nodes report battery and sensor health over BLE 5 to an ESP32-S3 gateway. Gateway retains a bounded local event queue and serves a local status page/API; optional MQTT forwards site-scoped events to a FastAPI service and React Native staff view. No camera, microphone, identity, occupancy count, or visitor-level data. Internet loss does not stop local observations or manual inspection.

Mat conductivity is highly installation-dependent and can be affected by salt, detergent, mat material, and condensation. Readings are relative trends after site calibration, never a wet-floor measurement. Staff inspection and locally required warning signs remain mandatory.

## Nodes and reference interfaces

All prototype electronics are SELV 3.3 V. No mains, heater, fan, valve, or floor machinery is controlled. Power from certified USB supplies for powered devices; nodes sleep on protected AA batteries. A production enclosure must protect electronics from cleaning fluids and trip hazards.

| Node | Reference parts | Interface/power |
|---|---|---|
| Gateway | ESP32-S3-WROOM-1-N8, SSD1306 OLED | USB 5 V; I²C GPIO8 SDA/GPIO9 SCL; BLE/Wi-Fi |
| Mat node | nRF52840 module (Raytac MDBT50Q-RX), interdigitated copper sensing electrodes, 100 kΩ series resistor | 2×AA NiMH; electrode divider to ADC P0.04; BLE |
| Door/context node | nRF52840 module, dry-contact reed switch, check-in button | 2×AA NiMH; reed P0.05 and button P0.06 with pull-ups; BLE |
| Staff puck | RP2040 Pico W, three buttons, status LED | USB 5 V; buttons GPIO10-12; BLE through Pico W radio is not assumed interoperable in this prototype; USB serial to gateway during MVP |

Puck is an optional wired check-in peripheral: USB CDC to gateway, not part of BLE mesh. Node part/module variants and GPIO mapping require board-level review against selected module pinout before fabrication. No PCB or validated KiCad schematic is supplied; connection-level notes are the design baseline.

## Shared event protocol

JSON UTF-8 envelope, maximum 512 bytes: `{"v":1,"node":"mat-01","seq":42,"ts":1730000000,"kind":"mat_sample","value":0.31,"unit":"relative","battery_mv":2780}`. `seq` is uint32 and wraps modulo 2^32; receivers reject duplicate sequence numbers and mark gaps, but unauthenticated BLE advertisements are not trusted. `ts` is UTC seconds, zero means unknown. Supported kinds: `mat_sample` (0..1 relative), `door_open` (boolean), `battery` (mV), `staff_checkin` (enumerated `checked|changed|drying`). Units and privacy constraints are specified in `docs/protocol.md`. MQTT topic `entrydry/v1/{site}/{node}/event`, QoS 1, non-retained; broker ACLs must restrict each node to its own topic. Prototype does not implement BLE authentication or production broker identity.

## Software and ML status

`firmware/` contains portable C event parsing/validation, not vendor-SDK board firmware. `software/dashboard/` is a FastAPI prototype with in-memory state, no authentication or persistence. `software/ml-pipeline/` provides deterministic synthetic-data baseline exploration only; no trained or validated model. ML is optional and cannot trigger controls or safety decisions. `software/mobile-app/` is a clearly marked interface stub. Local inspection and posted warning signs remain the operational response.

## Failure and safety behavior

- Gateway or network loss: manual inspection continues; queued observations may be lost at power loss, and dashboard marks last update stale after 15 minutes.
- Sensor disconnected/shorted, invalid calibration, low battery, or sequence gap: report `unknown`/maintenance required, never infer dry.
- Wetness alarm or staff event never removes signage or closes an area. Staff retain authority and follow facility procedures.
- No remote actuation or OTA implementation. Do not expose the prototype API to the public Internet.

## Layout and checks

- `schematic/README.md`: conceptual wiring and explicit validation gaps.
- `hardware/bom/`: one CSV per device role.
- `firmware/common/`: portable protocol definitions and tests.
- `software/dashboard/`: API and tests.
- `software/ml-pipeline/`: reproducible synthetic baseline script.
- `software/mobile-app/`: UI stub.
- `docs/`: architecture, protocol and API.
- `scripts/`: local test runner and sensor calibration helper.

Prototype maturity: no physical build, KiCad ERC, radio, EMC, calibration validation, field trial, or production security testing has been performed. Run `./scripts/check.sh` for host-side checks.
