# CivicBoard architecture

Roles: frame nodes sense only board-door state/lux and accept explicit staff button input; staff puck submits review attention; gateway aggregates and timestamps; optional FastAPI/MQTT service and mobile client display state. BLE advertisements are short-range, lossy, and non-confidential. Gateway queue is bounded (256 events); network loss does not prevent local events. Internet reconnection publishes queued events in order with idempotent event IDs. No automatic notices or public-facing safety claims.

Power domains: USB-C 5 V SELV input to gateway buck/LDO 3.3 V; radio/logic budget target 500 mA peak (verify module transient current and regulator thermal margin). Frame and puck use two rechargeable AA cells with protected holder and 3.3 V regulator; low-battery threshold is a conservative firmware placeholder to be calibrated. No battery charging circuit is included. All exposed ports remain low voltage. Brownout causes safe reboot; no actuators exist.

Operational states: fresh (<24 h), stale (>=24 h), unknown (never observed or clock uncertain), and attention (explicit staff check-in or overdue review). Sensor failure, queue overflow, time uncertainty, and cloud outage are visible fault states. Recovery never silently marks a board reviewed. Do not rely on CivicBoard for emergency notices or legal notice compliance.

Prototype boundary: schematic notes describe intended connections, not checked electrical designs. Validate exact module variants, antenna keep-out, decoupling, ESD, enclosure, battery life, and applicable radio rules before deployment.
