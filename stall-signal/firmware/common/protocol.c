#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

#define STALLSIGNAL_MAX_FRAME 256
/* Validate bounded envelope bytes only; semantic JSON parsing belongs to gateway. */
bool ss_frame_length_ok(size_t n) { return n > 0 && n <= STALLSIGNAL_MAX_FRAME; }
bool ss_sequence_newer(uint32_t incoming, uint32_t previous) {
    return (int32_t)(incoming - previous) > 0;
}
