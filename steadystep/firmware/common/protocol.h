#ifndef STEADYSTEP_PROTOCOL_H
#define STEADYSTEP_PROTOCOL_H
#include <stddef.h>
#include <stdint.h>
#define SS_MAX_PAYLOAD 256u
/* Reject malformed JSON-ish status records before any field use. Full JSON parsing
 * and authenticated BLE framing belong in the target application. */
int ss_payload_valid(const uint8_t *data, size_t length);
#endif
