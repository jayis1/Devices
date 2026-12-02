# AirDry — low-voltage entryway drying and readiness system

Status: prototype reference design, not a certified appliance or mold-prevention product. AirDry helps households and small shared facilities manage wet shoes, gloves, and coats after rain or snow. It combines rack mass-change observations with room humidity and a manually confirmed item check-in to estimate drying progress and remind users to retrieve items. Unlike DryCycle (passive indoor laundry drying), AirDry is limited to entryway footwear and outerwear and includes dedicated rack load sensing and localized airflow control. No cameras, microphones, identity tracking, heated air, or mains switching.

## User workflow and architecture

Three hardware nodes plus a gateway: a Raspberry Pi Zero 2 W hub, one or more ESP32-C3 rack nodes, and an ESP32-C3 room climate node. Rack node load cells measure aggregate rack mass (not individual garments); room node samples temperature and relative humidity. Nodes report over BLE 5.0 to the hub. A separately powered 5 V SELV fan module moves ambient air through a guarded rack duct; hub control is bounded and may be disabled using a physical switch. Fan airflow is not heated. A local status page shows observed mass trend, room conditions, last report age, and user-entered item labels (stored locally).

Design goals (not measured): one update per 30 s; stale after 180 s; BLE indoor coverage subject to site survey; hub continues local display and fan policy without Internet; optional authenticated MQTT/TLS export. Loss of sensor, stale data, hub reboot, or sensor disagreement disables automatic fan requests and reports unknown. Fan always stops on controller fault or physical disable. This is not a clothes-dryer substitute: do not dry soaked items, flammables, or items requiring controlled drying. Keep airflow clear and supervise children and pets.

## Hardware and interfaces

- Hub: Raspberry Pi Zero 2 W, 5 V USB-C certified supply, BLE/Wi-Fi. Current FastAPI scaffold stores only in-memory latest status; SQLite persistence, BLE gateway, and local UI remain future work. Cloud is optional.
- Rack node: ESP32-C3-MINI-1-N4 at 3.3 V; four 50 kg half-bridge load cells into HX711 (3.3 V excitation, DOUT GPIO4, SCK GPIO5); BLE; status LED GPIO8; zero button GPIO9. The HX711 wiring and mechanical load path require calibration; total rated load is determined by the chosen platform and mechanical structure, not the summed cell label rating alone.
- Climate node: ESP32-C3-MINI-1-N4; SHT31-DIS-B at I²C 0x44, SDA GPIO6/SCL GPIO7 with 4.7 kΩ pullups to 3.3 V; BLE; status LED GPIO8. Sensor is room context, not a mold detector.
- Air mover: external, listed 5 V SELV brushless fan with guard and manufacturer-rated supply, switched by a logic-level MOSFET module (gate GPIO3, 100 kΩ pulldown, common ground); physical enable switch in series with fan supply. Fan and supply are separate from sensor-node batteries. No heater, no mains circuit, no unattended operation required.

Pin assignments are reference targets for ESP32-C3 modules and must be checked against the exact module breakout, boot configuration, and board revision. Do not connect load-cell or fan currents through module GPIO. Each node uses a protected USB 5 V input and a 3.3 V regulator rated for radio peaks; prototype BOM/regulator selection must be reviewed against the chosen board.

## Wire format and failure behavior

Proposed BLE GATT payload is UTF-8 JSON, maximum 256 bytes: `{"v":1,"id":"rack-01","seq":42,"kind":"rack","uptime_s":900,"mass_g":1820,"valid":true}`. Climate kind uses finite `temp_c_x100` and `rh_pct_x100` integers. IDs are intended to be provisioned locally; sequence is monotonic per boot and uptime distinguishes reboot. A production receiver should reject unknown version, oversized input, invalid UTF-8, duplicate sequence, non-finite/out-of-range values, or wrong kind fields. The current C host parser implements a separate compact payload schema documented in `docs/protocol.md`; BLE transport, stale-state evaluation, and event retention are not implemented. The proposed message format has no cryptographic authentication; BLE pairing, unique credentials, secure boot, revocation, TLS MQTT, and network authorization are required before deployment beyond a trusted lab. CRC is not authentication.

Fan policy is deliberately conservative: only explicit enable, valid fresh room and rack status, and a user-selected bounded schedule can request airflow. Maximum continuous run 20 minutes, then 10-minute rest; no control based on ML. Physical disable always overrides software. No remote fan commands. Sensor fault, stale state, over-range load, or hub loss leaves fan off. Manual ventilation and normal appliance safety remain the user's responsibility.

## Bill of materials (prototype; verify exact variants)

| Node | Part | Qty | Purpose |
|---|---|---:|---|
| Hub | Raspberry Pi Zero 2 W | 1 | BLE gateway/local dashboard |
| Hub | Certified 5 V USB-C supply, 2.5 A | 1 | Hub power |
| Rack | ESP32-C3-MINI-1-N4 module | 1 per rack | BLE controller |
| Rack | HX711 load-cell ADC breakout, 3.3 V logic | 1 | Bridge measurement |
| Rack | 50 kg half-bridge load cell | 4 | Platform sensing; mechanical design required |
| Rack | Momentary zero button, LED, resistors | 1 set | Local setup/status |
| Climate | ESP32-C3-MINI-1-N4 module | 1 | BLE controller |
| Climate | Sensirion SHT31-DIS-B | 1 | Temperature/RH |
| Climate | 4.7 kΩ resistor | 2 | I²C pullups |
| Air mover | Guarded 5 V brushless fan, manufacturer-rated | 1 | Unheated airflow |
| Air mover | Logic-level MOSFET module with pulldown | 1 | Low-side fan switching |
| Air mover | Physical series enable switch and 5 V supply | 1 each | Independent disable/power |

BOM is a sourcing starting point, not a procurement guarantee. Validate cell geometry, load-cell wiring, bridge excitation, module regulator, fan stall current, MOSFET dissipation, wiring protection, airflow, enclosure ingress, and calibration on the actual build.

## Repository contents and status

`firmware/` contains portable C protocol validation and node sampling-loop examples; they are not vendor-SDK images and hardware drivers/BLE GATT integration remain unimplemented. Build the parser tests with `scripts/check-firmware.sh`. `software/dashboard/` provides an in-memory FastAPI status endpoint and optional MQTT publisher; test with `python -m unittest`. `software/ml-pipeline/train_baseline.py` trains a deterministic synthetic-data baseline solely to exercise the pipeline; metrics are not evidence of real-world drying performance. `software/mobile-app/` is a React Native display scaffold, not a released app. The schematics are pin-level text design records, not native KiCad files or fabrication data.

## Privacy, deployment, validation

No raw personal data is required. User labels remain local and can be deleted by clearing local records; MQTT export is opt-in and should omit labels. Bind the dashboard to loopback by default; LAN exposure needs authentication and TLS termination. Before physical use validate load platform, sensor drift, radio coverage, fan guard and thermal behavior, power transients, fault behavior, BLE security, backend access controls, and local appliance/electrical requirements. No manufacturing, regulatory, performance, mold, or health claim is made.