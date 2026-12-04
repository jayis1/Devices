# Schematic source proposal

These connection schedules are the schematic-level proposal; they are not native KiCad projects or reviewed electrical schematics. Translate and review in KiCad before hardware fabrication.

## Count head (ESP32-C3-MINI-1)

- 5 V USB input → protected 5 V rail → 3.3 V regulator sized for ESP32 Wi-Fi peaks; common ground.
- SDA GPIO4, SCL GPIO5, I²C pull-ups to 3.3 V. VL53L1X #1 XSHUT GPIO6; #2 XSHUT GPIO7; configure unique addresses after reset. Check ESP32-C3 module pin availability against exact module datasheet.
- UART0 TX/RX exposed on programming/test pads; EN and BOOT accessible. Add local decoupling per module datasheets.
- Sensor breakout boards may contain regulators/level shifters; verify before populating pull-ups or powering.

## Gateway

- Raspberry Pi Zero 2 W powered by regulated 5 V USB supply.
- E-paper SPI: SCLK GPIO11, MOSI GPIO10, CS GPIO8, DC GPIO25, RESET GPIO17, BUSY GPIO24 (BCM numbering); confirm connector and panel variant before wiring. Common ground, 3.3 V logic only.

No node has a roadway output, relay, or mains interface. This proposal has no ERC evidence or footprints and must not be treated as manufacturing-ready.
