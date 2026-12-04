# Architecture and build notes

## Node roles
Tray node reports weight deltas and explicit volunteer handoff button presses. The context node reports temperature, relative humidity and illuminance. The Raspberry Pi Zero 2 W hosts the local API and optional MQTT broker; device telemetry remains local. A phone on the trusted site LAN reads the API. Nodes continue sampling during gateway loss and hold a bounded 256-event queue, oldest-first, expiring events at 24 h. Gateway marks delayed events; it must not silently represent them as current inventory.

## Candidate electrical design
Both sensor nodes use ESP32-C3-MINI-1 (3.0–3.6 V module supply), fed from regulated 3.3 V derived from a 5 V USB input. Tray board: HX711 powered at 3.3 V with 5 kg single-point load cell selected to match the platform; 100 nF local bypass, 10 µF bulk, DT GPIO4, SCK GPIO5, momentary button GPIO3 to ground. Context board: SHT31-DIS-B2.5KS and VEML7700-TR I²C devices at 3.3 V, SDA GPIO6/SCL GPIO7, shared 4.7 kΩ pullups to 3.3 V, 100 nF per IC. Confirm address straps and bus capacitance in final layout. Expose USB-UART/JTAG programming, EN and boot access; module antenna keep-out per Espressif reference design. Pi Zero 2 W uses regulated 5 V USB and microSD. No battery or actuator.

Power estimate: prototype USB supplies sized 5 V/1 A per sensor node and 5 V/2 A gateway. Peak and sleep currents depend on Wi-Fi duty cycle and selected regulator; measure before thermal or battery design. The load platform needs mechanical overload stops and calibration. Verify module pin multiplexing against the selected board revision before PCB design.

## Data handling
The API retains only node telemetry and explicit fixed-choice handoff events; no person fields are accepted. Optional MQTT ingestion requires unique credentials and TLS. No remote actuation endpoint exists. A deployment must add operator authentication, secure provisioning, rate limiting, retention deletion, and access controls before use on an untrusted network.

## Limitations
This repository provides no fabricated PCB, KiCad design, radio compliance test, sensor calibration certificate, or field study. Part numbers are candidates and availability is not checked. Mobile app is a stub. ML code is synthetic demonstration only.