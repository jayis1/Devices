# pin-level design records — not KiCad schematics

These records are not CAD source and are not fabrication-ready. ESP32-C3 module selection, reference decoupling, antenna keep-out, connector protection, and footprints need review in a native KiCad design before fabrication. Pin mapping documented in `../docs/architecture.md`.

Stall node: ESP32-C3-MINI-1-N4; GPIO4 contact input to ground when door closed, pull-up; GPIO5 momentary service button to ground, pull-up; GPIO6 LED through 1 kΩ to ground. 3V3 rail decouple 100 nF + 10 µF at module; protected cell to regulator, exact regulator/cell protections require finalized sourcing. USB/UART programming pads: 3V3, GND, TXD, RXD, EN, GPIO9/BOOT. Validate strapping-pin constraints against selected module revision.

Supply node: GPIO2-5 dry-contact inputs with pull-ups, GPIO6 service button. Each contact cable requires site-rated ESD/transient protection and input conditioning before deployment; not specified as a buildable circuit yet.
