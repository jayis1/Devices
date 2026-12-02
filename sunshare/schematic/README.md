# Schematic connection records (not KiCad or fabrication files)

Solar observer: ESP32-C3 module at 3V3; GPIO0 ← panel divider midpoint (100k top / 10k bottom); GPIO4 ← battery divider (100k/100k); divider grounds to SELV reference; series input resistance and panel-rated TVS still require engineering selection. USB 5V powers MCU through a rated regulator. GPIO8 LED through resistor; GPIO9 button to ground with pull-up.

Bay observer: ESP32-C3 at 3V3. Each commercial 5V USB VBUS drives PC817 LED via 1k resistor; optocoupler transistor collector to GPIO4/GPIO5 with 10k pull-up to 3V3 and emitter to observer ground. This detects presence, not current. GPIO8 LED, GPIO9 button. Confirm isolation layout and optocoupler CTR. Commercial output remains independent.

All pins are tentative module breakout assignments. Verify exact board pin mux/ADC characteristics, protection, creepage, regulator, and assembly before use.
