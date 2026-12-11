#ifndef CRAFTCIRCLE_PROTOCOL_H
#define CRAFTCIRCLE_PROTOCOL_H
#include <stdbool.h>
#include <stdint.h>
#define CC_PROTOCOL_VERSION 1
#define CC_MAX_PAYLOAD 1024
#define CC_ID_MAX 32
/* Wire contract: UTF-8 JSON {v,device,seq,kind,category,delta,status}; omitted fields are null. */
typedef enum { CC_MATERIAL=1, CC_STATION=2 } cc_kind_t;
typedef struct { uint8_t version; char device[CC_ID_MAX]; uint32_t seq; cc_kind_t kind; int16_t delta; uint8_t status; } cc_event_t;
static inline bool cc_event_valid(const cc_event_t *e) {
  return e && e->version == CC_PROTOCOL_VERSION && e->device[0] != '\0' &&
    (e->kind == CC_MATERIAL ? (e->delta >= -1 && e->delta <= 1) :
     (e->kind == CC_STATION && e->status <= 2));
}
#endif
