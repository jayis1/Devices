# Provisional schematic sources

Not yet verified by KiCad ERC; `kicad-cli` was not present when this proposal was authored. These files are minimal electrical connection source sketches, not reviewed PCB schematics or fabrication data. Validate symbols, footprints, protection, grounding, connector ratings and module datasheets before use.

Each ESP32-C3 module uses 3V3/GND and USB 5V input through a 3.3V regulator; HX711 VCC=3V3, GND common, DOUT=GPIO4, SCK=GPIO5, load-cell E+/E-/A+/A- to the module-specific bridge. Momentary check-in switch connects GPIO3 to GND with internal pull-up. GPIO3 is a proposed input only. These pin choices need review against exact module variant and board boot configuration.
