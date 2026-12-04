#ifndef SEEDLING_CIRCLE_EVENT_H
#define SEEDLING_CIRCLE_EVENT_H
#include <stdint.h>
typedef enum { SC_TRAY_WEIGHT=1, SC_HANDOFF=2, SC_AMBIENT=3 } sc_kind;
typedef enum { SC_OFFERED=1, SC_TAKEN=2, SC_CHECKED=3 } sc_action;
typedef struct {
    uint8_t version; const char *node_id, *boot_id, *kind; sc_kind type;
    int has_weight, weight_g; sc_action action;
    int has_temp, has_rh, has_lux; float temp_c, rh_pct; int lux;
} sc_event;
int sc_validate(const sc_event *event);
#endif
