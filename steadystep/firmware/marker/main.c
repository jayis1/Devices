/* Prototype marker loop: hardware-specific GPIO/BLE drivers intentionally omitted.
 * Local lamp behavior is independent of gateway connectivity. */
#include <stdint.h>
#include "../common/protocol.h"
int marker_status(uint16_t battery_mv, int optical_self_test) {
    return battery_mv >= 3300u && optical_self_test != 0;
}
