#include "protocol.h"
#include <string.h>
int ss_payload_valid(const uint8_t *data, size_t length) {
    if (!data || length < 2u || length > SS_MAX_PAYLOAD) return 0;
    if (data[0] != '{' || data[length - 1u] != '}') return 0;
    if (memchr(data, '\0', length) != NULL) return 0;
    return 1;
}
