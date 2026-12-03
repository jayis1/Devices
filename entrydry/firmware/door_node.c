#include <stdint.h>
/* Hardware SDK integration intentionally omitted; reed debounce and BLE transport remain TODO. */
int door_node_event(uint8_t pin_level, uint8_t *is_open) {
 if (!is_open || pin_level > 1) return -1;
 *is_open=(uint8_t)!pin_level;
 return 0;
}
