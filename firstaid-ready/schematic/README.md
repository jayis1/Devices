# Connection-level design notes (not KiCad schematics)

These notes are not fabrication files and have not undergone ERC. Use module reference designs and verify exact board revisions before layout.

Hub ESP32-S3-WROOM-1-N8 (3V3): GPIO8 SDA and GPIO9 SCL to SSD1306 OLED and DS3231 RTC, shared bus with 4.7 kΩ pullups to 3V3, unique I²C addresses 0x3C and 0x68. USB-C 5 V feeds a regulated 3.3 V development board input; do not connect USB 5 V to GPIO. Reserve GPIO0 boot strap and native USB pins per module datasheet; use USB serial/JTAG for debug. No battery/charging circuit is specified.

Cabinet Raytac MDBT50Q-RX module: reed switch from P0.11 to ground, momentary check button P0.12 to ground; enable internal pull-ups and debounce in firmware. Power through the module's approved 3 V rail from a protected 2×AA NiMH supply; do not apply 5 V. SWDIO/SWDCLK and reset accessible on keyed programming pads. Radio antenna keepout per module datasheet. No charging; remove cells for service.

Intake dock RP2040 Pico: GPIO0/1 UART0 to a qualified nRF52840 BLE bridge (3.3 V UART); common ground; GPIO14/15 buttons with pull-ups; GPIO16 status LED through 1 kΩ. USB powers Pico at 5 V through board input. USB scanner keyboard-wedge mode requires a host and is optional; standalone implementation uses a UART scanner verified at 3.3 V. Debug via SWD pads or USB boot mode. Bridge/module is omitted from this node's BOM pending interface selection.

No node controls medical supplies. Provide strain relief, reverse-polarity protection at battery connector, local decoupling (100 nF at each module plus board-recommended bulk capacitance), and accessible service connectors. Radio regional compliance and enclosure testing are outstanding.