# Schematic notes (not KiCad schematics)

These are connection-level design notes only. They are not validated electrical schematics, PCB layouts, or fabrication outputs. Verify exact module revisions and datasheets before wiring.

- Hub: Pi Zero 2 W USB 5 V supply; private Wi-Fi LAN; local storage.
- Door sentinel: ESP32-C6-WROOM-1; LD2410C UART TX -> GPIO16 (RX), RX <- GPIO17 (TX), common ground; confirm logic levels and UART pinout for exact LD2410C revision. 5 V input powers module only via documented carrier regulation; otherwise use regulated supply rails per module datasheet.
- Marker: ESP32-C6 GPIO4 -> 74AHCT1G125 input; buffer output -> LED DIN; buffer powered 5 V, decoupled; button GPIO5 to ground with pull-up; LED supply fused and sized to actual strip; common ground. Firmware output defaults low/off.

Add reset/programming access, decoupling, reverse-polarity protection and strain relief in any custom PCB/enclosure revision; these are not designed here.