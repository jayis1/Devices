#ifndef STALLSIGNAL_PROTOCOL_H
#define STALLSIGNAL_PROTOCOL_H
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#define STALLSIGNAL_MAX_FRAME 256
bool ss_frame_length_ok(size_t n);
bool ss_sequence_newer(uint32_t incoming, uint32_t previous);
#endif
