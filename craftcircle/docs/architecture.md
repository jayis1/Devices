# System architecture

Three-node local-first workshop prototype: two ESP32-C6 USB-powered check-in stations publish explicit events over Wi-Fi to a Raspberry Pi Zero 2 W hub. The hub is intended to host Mosquitto, FastAPI, SQLite journal and optional mobile client; only the API demonstration currently exists. Cloud synchronization is deliberately omitted. The system addresses wasted volunteer time finding shared consumables and station state without identifying makers.

Power: each peripheral runs from regulated USB 5 V through its development board regulator; buttons are dry contacts to ground, LED limited by 1 kΩ. Hub uses independent 5 V USB supply. No battery, mains switching, or external actuator. Verify board revision, GPIO availability and supply margin before assembly.

Availability: lost internet does not matter to the local concept; lost WLAN or hub means check-ins are not recorded (firmware queue remains TODO). A false-ready report is possible, so UI must show who/what source and timestamp only if manually provided; never represent it as a safety check. Security requirements are per-device credentials, TLS, broker ACL, authenticated API and secured isolated LAN. These are not implemented in the prototype.
