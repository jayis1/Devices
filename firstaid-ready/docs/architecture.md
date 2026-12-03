# Architecture and risk notes

Cabinet contact/button -> nRF52840 -> BLE event -> ESP32-S3 hub (timestamp, bounded queue, display) -> optional MQTT/TLS -> FastAPI prototype -> mobile status client. RP2040 intake dock is an explicit user-operated inventory source; production BLE bridge and scanner interface remain to be selected. Physical paper checklist remains the offline fallback.

Trust boundaries: node radio is observable/untrusted; gateway-to-service TLS and unique credentials are mandatory for deployment; service/app require authentication and site scoping. Do not log item descriptions or personal health information. Use opaque site/kit identifiers, minimum necessary inventory, retention limits, user deletion, and no identity analytics. Firmware signing, enrollment/revocation, durable storage, authentication, and broker ACL are production requirements absent from this reference.

Threats include spoof/replay, malformed payloads, duplicate/delayed events, clock drift, dead battery, stuck switch, full storage, lost gateway, broker outage, incorrect expiry input, and component substitution. Conservative response: label inventory state unknown/stale; never claim kit completeness or medical suitability; use visual inspection and paper checklist. No automatic dispensing, treatment, or emergency dispatch. Human inspection supersedes software.

Power domains: USB 5 V at hub/dock, regulated 3.3 V logic, protected 2×AA NiMH at cabinet. No charging at remote node. Detailed electrical/power budget, RF range, enclosure, environmental and EMC tests are not performed. Architecture is an early prototype reference, not a validated build package.
