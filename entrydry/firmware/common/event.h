#ifndef ENTRYDRY_EVENT_H
#define ENTRYDRY_EVENT_H
#include <stddef.h>
#include <stdint.h>
typedef struct { char node[33]; uint32_t seq; uint32_t ts; char kind[20]; double value; char unit[16]; uint8_t has_value; } entrydry_event_t;
/* Parse required fields and validate bounded JSON. Returns 0 on valid envelope, -1 otherwise. */
int entrydry_parse(const char *json, size_t len, entrydry_event_t *out);
#endif
