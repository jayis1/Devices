#include "../common/protocol.h"
/* ESP-IDF 5.x entry point; status buttons map ready=0, reset-needed=1, out-of-service=2. */
void app_main(void) {
  cc_event_t e = {.version=CC_PROTOCOL_VERSION,.device="project-beacon-01",.seq=1,.kind=CC_STATION,.status=0};
  if (!cc_event_valid(&e)) return;
  /* TODO: debounce GPIO, persist monotonic sequence, enqueue event, reconnect MQTT QoS 1. */
}
