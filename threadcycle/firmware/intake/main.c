#include <stdint.h>
#include "../common/protocol.c"
/* Intake adapter sketch: initialize HX711, tare with empty platform, then
 * accept a human-selected category button and enqueue a bounded record.
 * GPIO4/5 HX711 DOUT/SCK; GPIO6/7/8 buttons. Hardware adapter TODO. */
int intake_sample(int32_t calibrated_mass_g, uint32_t seq) {
    tc_record_t r = { .schema=TC_SCHEMA, .node_id="intake-01", .boot_id="boot-demo",
                      .seq=seq, .kind=TC_INTAKE, .value=calibrated_mass_g };
    return tc_record_valid(&r);
}
