# Verification record

Environment checked: Python 3.13.5, GCC and CMake installed; `kicad-cli` unavailable. Run from repository root:

- `pytest -q foodshare/software/dashboard` — backend event validation and duplicate tests (3 passed).
- `gcc -std=c11 -Wall -Wextra -Werror foodshare/firmware/common/event.c foodshare/firmware/test_event.c -o /tmp/foodshare-test && /tmp/foodshare-test` — host event contract test.
- `python3 foodshare/software/ml-pipeline/train.py` — deterministic synthetic baseline smoke test; not model validation.

Not verified: ESP-IDF target builds, KiCad ERC, PCB, RF, physical calibration, load accuracy, enclosure/sanitation, production MQTT/TLS broker, native React Native build, deployment or any real-world food handling outcome. Schematics are source-level connection proposals; do not fabricate without engineering review.
