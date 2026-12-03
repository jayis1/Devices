# EntryDry conceptual wiring notes

Not KiCad schematics and not fabrication-ready. Each node uses a 3.3 V domain; verify exact module pinouts, regulator limits, decoupling, ESD, and battery protection before drawing a PCB. Do not connect any mains circuit.

Gateway: ESP32-S3-WROOM-1-N8 module, USB 5 V input to module's recommended supply design; OLED SSD1306 I²C SDA GPIO8/SCL GPIO9 with 4.7 kΩ pullups to 3.3 V. BLE receives nodes; Wi-Fi is optional forwarding only.

Mat node: nRF52840 module; two electrodes form a resistive divider read through 100 kΩ series protection on P0.04. Firmware duty-cycles the divider so electrodes are not continuously biased. Add local decoupling per module reference design; electrode connector must be sealed and replaceable. Baseline is site-specific.

Door node: dry-contact reed and momentary button each connect GPIO P0.05/P0.06 to ground with internal pull-up; debounce in firmware. This is a context signal only, not a security or occupancy sensor.

Staff puck: Pico W GPIO10-12 button inputs to ground with pull-ups, GPIO13 status LED through 1 kΩ. USB CDC connects to gateway; no BLE interoperability claim. USB power only.

Battery nodes: 2×AA NiMH nominal 2.4 V requires a verified 3.3 V boost converter design before use; this document does not specify a regulator or battery-protection circuit, so battery operation is not build-ready. Prototype validation must begin on current-limited bench power.