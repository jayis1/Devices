#include <stdbool.h>
#include <stdint.h>

/* Portable behavior sketch. GPIO, BLE and debouncing require target integration. */
typedef struct { uint8_t input_count; bool valid[4]; bool low[4]; bool service; } supply_sample_t;
unsigned supply_low_count(const supply_sample_t *s) {
    unsigned n = 0;
    if (!s || s->input_count > 4) return 0;
    for (unsigned i = 0; i < s->input_count; ++i) if (s->valid[i] && s->low[i]) ++n;
    return n;
}
