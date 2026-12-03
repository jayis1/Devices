/* Gateway firmware integration seam; platform-specific ESP-IDF setup is not included. */
#include <stdint.h>
#include "../common/protocol.h"

/* The platform adapter validates packets, stamps time, queues bounded records,
 * and publishes JSON only after authenticated gateway provisioning. */
int gateway_accept_ble_event(const uint8_t *packet, unsigned length,
                             uint8_t *role, uint16_t *boot,
                             uint16_t *sequence, uint8_t *event,
                             uint16_t *value) {
    return cb_decode(packet, length, role, boot, sequence, event, value);
}
