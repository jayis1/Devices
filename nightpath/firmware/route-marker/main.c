#include "common/protocol.h"

/* Portable policy core: call from target loop after parsing an authenticated,
 * configured command. Hardware integration/ESP-IDF project is not included. */
int marker_should_light(int valid, int brightness, int ttl_s) {
    if (!valid || !np_valid_light(brightness, ttl_s) || brightness == 0) return 0;
    return 1;
}
