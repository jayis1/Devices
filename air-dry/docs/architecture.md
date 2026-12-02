# AirDry architecture

Rack load cells measure aggregate mass only; a room sentinel provides temperature/RH context; a BLE gateway timestamps and displays status. The hub may request a guarded, externally powered 5 V fan only under an explicit local enable and fresh valid readings. A hardware switch interrupts fan power. Nothing is heated and no cloud command can actuate the fan.

Data path: sensors -> ESP32-C3 sample loop -> BLE GATT (not implemented) -> Raspberry Pi gateway -> FastAPI local status API -> optional future MQTT/TLS export. Current repository implements bounded protocol helper, API validation and a synthetic ML smoke baseline; it does not yet implement target sensor drivers, BLE integration, MQTT transport, persistence, fan-control firmware, or a functioning app.

Failure policy: invalid/out-of-range sensor value, stale node (>180s), sequence rollback, hub reboot, or BLE loss must show unknown and leave fan off. Manual switch controls fan power independently. Local functions must not require Internet. These are design requirements, not bench verified.

Power domains: gateway 5V supply; rack and climate node protected supply -> module regulator at 3.3V; fan separate 5V SELV supply. Grounds join only at the fan switching interface as required by the selected module. Check stall current, fusing, wiring, regulator transient response, and thermal conditions before assembly.
