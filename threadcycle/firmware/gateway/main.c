#include "../common/protocol.c"
/* Gateway adapter sketch: deduplicate records and enqueue locally before
 * attempting optional TLS MQTT uplink. No remote actuation interface. */
int gateway_accept(const tc_record_t *r) { return tc_record_valid(r); }
