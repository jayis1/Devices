# SunShare firmware status

`common/protocol.c` is portable host-testable framing validation. `solar-node/main.c` and `bay-node/main.c` are board integration placeholders; they are not vendor-SDK firmware and do not yet sample hardware or transmit BLE. `scripts/check.sh` tests only common protocol behavior and Python syntax. Do not treat this repository as a validated electrical design.
