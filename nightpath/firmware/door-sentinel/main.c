#include "common/protocol.h"

/* Target UART and Wi-Fi adapters are intentionally not included. Invalid or
 * unknown module input must not be published as a presence event. */
int doorway_event_allowed(const char *node_id, int uart_frame_valid) {
    return uart_frame_valid && np_valid_id(node_id);
}
