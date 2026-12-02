#ifndef SUNSHARE_PROTOCOL_H
#define SUNSHARE_PROTOCOL_H
#include <stddef.h>
#include <stdint.h>
#define SS_MAX_FRAME 32u
#define SS_VERSION 1u
/* Validate framing, CRC, supported kind and exact payload length. */
int ss_validate(const uint8_t *frame, size_t length);
uint16_t ss_crc16(const uint8_t *data, size_t length);
#endif
