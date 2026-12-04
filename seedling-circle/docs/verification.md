# Verification record

Software checks to run from the project directory:

1. `python3 -m unittest discover -s software/dashboard -v` — API schema, range, and duplicate handling.
2. `cc -std=c11 -Wall -Wextra -Werror firmware/common/event.c firmware/common/test_event.c -o /tmp/seedlingcircle-test && /tmp/seedlingcircle-test` — portable event validation.
3. `python3 software/ml-pipeline/train.py` — deterministic synthetic trend baseline.

No ESP-IDF project, KiCad schematic/layout, MQTT client/broker integration, React Native dependency install, hardware, RF, or field validation is included. Passing software tests is not evidence of electrical safety, plant viability, or real-world impact.