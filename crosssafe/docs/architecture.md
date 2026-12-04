# Architecture notes

Count heads observe opposite sides of one marked crossing. Sensor transitions are converted locally into a directional aggregate; raw distances are discarded immediately. A Pi gateway presents the latest 15-minute window and health state. A site may forward records to the backend over MQTT/TLS, but local operation remains useful without WAN access.

Power: each head receives regulated 5 V USB supply and uses 3.3 V logic. VL53L1X modules are powered and level-compatible per breakout-board documentation; use XSHUT to bring up two same-address sensors sequentially. Do not connect unspecified bare sensors directly to 5 V. Use strain relief, fused SELV supply, weather-rated enclosure and protected cable entries. The Pi and e-paper display use 3.3 V SPI logic. Verify actual module schematics before assembly.

The system has no actuator path. Unknown/stale states are explicit. Commissioning requires supervised manual counts to estimate site-specific missed/double-count rates; do not infer safety from the count. Proposed acceptance tests: both directions counted in correct order, stationary objects ignored, overlapping passages marked degraded, sensor disconnect raises fault within one window, reboot creates new boot_id, duplicate reports do not inflate totals, offline display declares its timestamp.
