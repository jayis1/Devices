# FirstAidReady

FirstAidReady is a local-first household and small-venue system for keeping first-aid kits findable, stocked, and within stated expiry dates. Unlike AEDReady's cabinet/inspection reminders, this system coordinates a home hub, multiple passive kit-cabinet nodes, and a scan/check-in dock to track user-entered inventory events. It offers inventory reminders only: it does not diagnose, recommend treatment, verify sterility, or dispatch emergencies.

## Prototype scope and status

Reference prototype; not a medical device and not a substitute for emergency services or professional inspection. The KiCad directory contains connection-level design notes, not validated KiCad schematics. Firmware is portable C demonstrating message framing; board builds, radio behavior, and hardware safety have not been independently validated. ML is a synthetic-data demonstration with no field performance claim. The React Native directory is a UI/API stub. No clinical or safety claims are made.

## System architecture

Three cooperating roles: (1) ESP32-S3 Home Hub receives BLE events, holds a bounded local queue, and presents overdue/unknown states; (2) nRF52840 Cabinet Node per kit records cabinet-open and physical check-in button events; (3) USB-connected Intake Dock (RP2040) accepts a barcode scanner's keyboard-wedge input or manual item-code entry and reports explicit restock/expiry observations to the hub. BLE 5 links cabinet and dock nodes to the hub; hub Wi-Fi/Ethernet forwards events to MQTT over TLS when configured. FastAPI exposes an HTTPS-shaped prototype API, and a React Native stub displays inventory state. A printed kit label and paper checklist remain usable without power or network.

Data flow: staff scans/enters item identifier and quantity/expiry date -> dock emits versioned event -> hub deduplicates and timestamps -> optional MQTT/API -> app shows last-known state and freshness. No person identity or household member activity is recorded. Sites should use opaque kit IDs and configure retention.

## Hardware reference

All prototype logic is 3.3 V. External power only; no mains switching, medication dispensing, or actuators. Use certified USB supplies and insulated enclosures. Node BOMs: `hardware/bom/`. Pin/net and assembly notes: `schematic/README.md`.

| Node | Main parts | Interfaces/power |
|---|---|---|
| Hub | ESP32-S3-WROOM-1-N8, SSD1306 128x64 OLED, DS3231 RTC | USB 5 V; I²C GPIO8/9; BLE/Wi-Fi |
| Cabinet | Raytac MDBT50Q-RX (nRF52840), SS-5GL2 reed switch, momentary button | 2×AA NiMH; reed/button GPIO inputs; BLE |
| Intake dock | Raspberry Pi Pico (RP2040), USB barcode keyboard-wedge scanner, two buttons, status LED | USB 5 V; UART0 GPIO0/1 reserved; USB HID scanner to host is optional; UART/BLE bridge is deployment-specific |

The dock communicates with the hub over BLE via a separately qualified nRF52840 bridge module; this deliberately keeps RP2040's non-radio role explicit. Battery chemistry, protection, enclosure, antenna clearance, and current budgets require engineering review before fabrication.

## Protocol and software

Protocol v1 is bounded and documented in `docs/protocol.md`; shared C framing lives in `firmware/common/protocol.h`. BLE advertising payloads are not confidential or authenticated. Do not send sensitive inventory details over untrusted radio; production must use authenticated pairing, unique identities, replay protection, TLS certificate validation, broker ACLs, and signed updates. MQTT topic convention: `firstaid/v1/{site}/{node}/event` with per-node publish-only authorization. Never place secrets in this repository.

`software/dashboard/` is a FastAPI in-memory prototype API. Add persistent storage, user authentication/authorization, MQTT ingestion, TLS termination, rate limits, and auditable deletion before deployment. `software/ml-pipeline/` is optional synthetic-data expiry-priority exploration; deterministic date rules remain authoritative. `software/mobile-app/` is an explicitly incomplete React Native screen stub.

## Failure behavior and privacy

Offline checklists and manual inspection continue when electronics fail. Hub outage means local node events may be lost; nodes do not trigger dangerous actions. Old, missing, malformed, or duplicate events are not represented as current stock. Each observation carries a sequence and timestamp; clock uncertainty is disclosed. Queue overflow must set a visible warning. Expiry dates and quantity are user-entered and may be wrong. Users can delete local history; a production deployment must document retention and deletion at every service boundary.

## Bring-up and checks

1. Assemble and electrically review modules, polarity, and enclosure before powering.
2. Flash target-specific firmware only after adding and validating board SDK configurations (not included in this prototype).
3. Run API tests: `cd software/dashboard && python -m pytest -q`.
4. Run synthetic baseline: `python software/ml-pipeline/train_baseline.py`.
5. Host-compile shared framing: `cc -std=c11 -Wall -Wextra -Werror -Ifirmware/common firmware/test_protocol.c -o /tmp/firstaid-protocol && /tmp/firstaid-protocol`.

This repository does not claim KiCad ERC, radio, EMC, clinical, or physical validation. Authorship: jayis1.
