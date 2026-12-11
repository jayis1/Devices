#include "../common/protocol.h"
/* ESP-IDF 5.x entry point; board GPIO and MQTT adapter are intentionally board-configured. */
void app_main(void) {
  cc_event_t e = {.version=CC_PROTOCOL_VERSION,.device="material-dock-01",.seq=1,.kind=CC_MATERIAL,.delta=1};
  if (!cc_event_valid(&e)) return;
  /* TODO: debounce GPIO, persist monotonic sequence, enqueue event, reconnect MQTT QoS 1. */
}
