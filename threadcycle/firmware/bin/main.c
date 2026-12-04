#include "../common/protocol.c"
/* Bin-node adapter sketch: VL53L0X I2C GPIO6/7; reed switch GPIO4.
 * Sensor readout and authenticated radio transport are hardware TODOs. */
int bin_sample(int32_t distance_mm, uint32_t seq) {
    tc_record_t r = { .schema=TC_SCHEMA, .node_id="bin-01", .boot_id="boot-demo",
                      .seq=seq, .kind=TC_BIN, .value=distance_mm };
    return tc_record_valid(&r);
}
