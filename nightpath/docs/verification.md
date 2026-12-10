# Verification status

Host-side checks: Python unit tests for event validation/status; BOM CSV field/count checks; portable C protocol parser compile. Run from repository root:

```sh
python3 -m unittest discover -s nightpath/software/dashboard -v
python3 nightpath/scripts/check_boms.py
cc -std=c11 -Wall -Wextra -Werror -c nightpath/firmware/common/protocol.c -o /tmp/nightpath-protocol.o
```

Not verified: ESP-IDF target builds (firmware files are portable examples, not full target projects), React Native build, KiCad ERC (wiring notes only), component exact-variant pin compatibility, radar detection through walls, electrical/thermal design, optical comfort, RF performance, or physical hardware. No dataset or ML metric is claimed. Prototype must not be marketed as fall prevention, emergency lighting, or a certified system.