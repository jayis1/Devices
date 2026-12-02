# Architecture and build notes

Authored by jayis1. Prototype only; not a sanitary condition or safety system.

```text
[door contact + service button] -- BLE --> [Pi Zero 2 W local gateway] <-- BLE -- [supply dry contacts]
                                                        | local HTTP read-only
                                                        +--> optional outbound MQTT TLS --> operator broker
[public display/app] -- read-only REST --> gateway; staff service flags require physical check-in
```

Distinct from restroom-supply-only readiness: temporary stall door context and dispenser stock cues are aggregated locally, without visitor identity or cameras. The latch is not occupancy truth; report is an uncertain convenience cue, never a promise of availability. Public API reveals aggregate free/in-use/unknown counts only.

Stall node proposed pin map: GPIO4 contact input (pull-up, closed-to-ground), GPIO5 service button, GPIO6 LED. Supply node: GPIO2-5 dry-contact inputs, GPIO6 staff button. Inputs must be debounced (30 ms) and open-circuit defaults to unknown, not low-stock/available. Pi GPIO is not electrically connected to remote nodes. ESP32 module supply: 3.3 V; use regulator and decoupling per Espressif reference design; antenna keep-out and module land pattern are board-design requirements, not verified here.

Power: prototype target average <1 mA per BLE node with deep-sleep reporting, but contact monitoring and radio peaks require measurement. Battery capacity/runtime not asserted. Provide replaceable protected pack and low-battery report; on brownout reboot to unknown. Supply node should be USB-powered SELV where practical. Do not mount battery or electronics where wet cleaning can ingress. No electrical isolation certification is claimed.

Failure cases: stale >180 s => unknown; door contact inconsistent for >20 min => unknown + service prompt; reboot => sequence resets with boot session; gateway clock unavailable => ordering uses receive time only; MQTT failure => bounded local latest-state store and retry; malformed/oversize frame => discard; no OTA is included. Manual observation remains the authority. Commission each contact and dispenser switch with staff; provide clear physical disconnect and accessible manual signage.

Native KiCad project/layout, enclosure CAD, target-SDK firmware, authenticated BLE provisioning, and physical measurements are intentionally not represented as complete. Validate site-specific privacy notice, accessibility, cleaning agents, radio coexistence, battery and fire requirements before any pilot.