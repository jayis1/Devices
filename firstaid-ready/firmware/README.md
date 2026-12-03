# firmware

Portable framing implementation and host test are provided. No target SDK projects or per-board peripheral drivers are included; add and validate ESP-IDF, nRF Connect SDK, and Pico SDK configurations before target flashing. Host protocol test: `cc -std=c11 -Wall -Wextra -Werror -Icommon test_protocol.c -o /tmp/firstaid-protocol && /tmp/firstaid-protocol`.
