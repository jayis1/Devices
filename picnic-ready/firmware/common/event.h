#ifndef PICNIC_EVENT_H
#define PICNIC_EVENT_H
#include <stdint.h>
typedef enum { PICNIC_CHECKED = 1, PICNIC_NEEDS_ATTENTION = 2 } picnic_state_t;
typedef struct { uint32_t sequence; picnic_state_t state; } picnic_event_t;
#endif
