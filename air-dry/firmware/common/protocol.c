#include "protocol.h"
#include <stdio.h>
#include <string.h>
#include <limits.h>

size_t airdry_encode_status(char *out, size_t cap, const char *id,
                            uint32_t seq, uint8_t kind, int32_t value) {
    if (!out || !id || kind < 1u || kind > 2u || strchr(id, '"') || strchr(id, '\\')) return 0;
    int n = snprintf(out, cap, "{\"v\":1,\"id\":\"%s\",\"seq\":%lu,\"kind\":%u,\"value\":%ld}", id, (unsigned long)seq, (unsigned)kind, (long)value);
    if (n < 0 || (size_t)n >= cap || (size_t)n > AIRDRY_MAX_FRAME) return 0;
    return (size_t)n;
}

bool airdry_decode_status(const char *buf, size_t len, airdry_status_t *out) {
    if (!buf || !out || len == 0u || len > AIRDRY_MAX_FRAME) return false;
    char frame[AIRDRY_MAX_FRAME + 1u];
    memcpy(frame, buf, len);
    frame[len] = '\0';
    unsigned version, kind;
    unsigned long seq;
    long value;
    int used = 0;
    if (sscanf(frame, "{\"v\":%u,\"id\":\"%*[^\"]\",\"seq\":%lu,\"kind\":%u,\"value\":%ld}%n", &version, &seq, &kind, &value, &used) != 4 || (size_t)used != len) return false;
    if (version != 1u || kind < 1u || kind > 2u || seq > UINT32_MAX || value < INT32_MIN || value > INT32_MAX) return false;
    if ((kind == 1u && (value < 0 || value > 200000)) || (kind == 2u && (value < -5000 || value > 10000))) return false;
    out->seq = (uint32_t)seq; out->kind = (uint8_t)kind; out->value = (int32_t)value;
    return true;
}
