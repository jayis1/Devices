#include "event.h"
static unsigned bounded_len(const char *s, unsigned limit) {
    unsigned n = 0;
    while (n < limit && s[n] != '\0') ++n;
    return n;
}

int sc_validate(const sc_event *e) {
    if (!e || e->version != 1 || !e->node_id || !e->boot_id || !e->kind) return 0;
    if (bounded_len(e->node_id, 33) == 0 || bounded_len(e->node_id, 33) > 32) return 0;
    if (bounded_len(e->boot_id, 37) == 0 || bounded_len(e->boot_id, 37) > 36) return 0;
    if (e->type == SC_TRAY_WEIGHT) return e->has_weight && e->weight_g >= -100000 && e->weight_g <= 100000;
    if (e->type == SC_HANDOFF) return e->action >= SC_OFFERED && e->action <= SC_CHECKED;
    if (e->type == SC_AMBIENT) return (e->has_temp && e->temp_c >= -40 && e->temp_c <= 85) || (e->has_rh && e->rh_pct >= 0 && e->rh_pct <= 100) || (e->has_lux && e->lux >= 0 && e->lux <= 200000);
    return 0;
}
