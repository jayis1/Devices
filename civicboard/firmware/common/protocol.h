#ifndef CIVICBOARD_PROTOCOL_H
#define CIVICBOARD_PROTOCOL_H
#include <stddef.h>
#include <stdint.h>
enum { CB_FRAME=1, CB_PUCK=2 };
enum { CB_HEARTBEAT=1, CB_OPENED=2, CB_LUX=3, CB_REVIEWED=4, CB_ATTENTION=5 };
#define CB_PACKET_SIZE 12u
uint16_t cb_crc16(const uint8_t *data, size_t length);
size_t cb_encode(uint8_t role, uint16_t boot, uint16_t seq, uint8_t event, uint16_t value, uint8_t out[CB_PACKET_SIZE]);
int cb_decode(const uint8_t *buf, size_t length, uint8_t *role, uint16_t *boot, uint16_t *seq, uint8_t *event, uint16_t *value);
#endif
