/* Prototype sentinel loop: replace with ESP-IDF/VEML7700/MAX17048 drivers. */
#include <stdint.h>
int sentinel_status(int sensor_ack, uint32_t milli_lux) {
    (void)milli_lux;
    return sensor_ack != 0;
}
