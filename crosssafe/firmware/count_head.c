#include <stdint.h>
#include <stdbool.h>

/* Portable count-head core. GPIO/ranging driver and persistent sequence
 * storage are platform adapters; this file never emits person-level data. */
typedef enum { CS_UNKNOWN=0, CS_VALID=1, CS_DEGRADED=2 } cs_quality_t;
typedef struct {
    uint32_t seq, a_to_b, b_to_a;
    cs_quality_t quality;
} cs_window_t;
typedef struct { uint16_t mm; bool valid; uint32_t ms; } cs_range_t;

typedef enum { WAIT_A, WAIT_B } cs_direction_t;
typedef struct {
    cs_direction_t state;
    uint32_t since_ms, timeout_ms;
    cs_window_t window;
} cs_counter_t;

void cs_init(cs_counter_t *c, uint32_t timeout_ms, uint32_t seq) {
    *c=(cs_counter_t){.state=WAIT_A,.timeout_ms=timeout_ms,
        .window={.seq=seq,.quality=CS_VALID}};
}
/* Caller supplies debounced range samples; thresholds require site calibration.
 * Invalid data marks the current interval degraded and never guesses a count. */
void cs_sample(cs_counter_t *c, cs_range_t a, cs_range_t b,
               uint16_t near_mm, uint32_t now_ms) {
    if (!a.valid || !b.valid) { c->window.quality=CS_DEGRADED; return; }
    bool an=a.mm < near_mm, bn=b.mm < near_mm;
    if ((uint32_t)(now_ms-c->since_ms)>c->timeout_ms && c->state==WAIT_B) {
        c->window.quality=CS_DEGRADED; c->state=WAIT_A;
    }
    if (c->state==WAIT_A && an && !bn) { c->state=WAIT_B; c->since_ms=now_ms; }
    else if (c->state==WAIT_B && bn && !an) { c->window.a_to_b++; c->state=WAIT_A; }
    else if (c->state==WAIT_B && an && !bn) { c->state=WAIT_A; }
    else if (c->state==WAIT_A && bn && !an) { c->state=WAIT_B; c->since_ms=now_ms; }
    else if (c->state==WAIT_B && an && bn) c->window.quality=CS_DEGRADED;
}
cs_window_t cs_close_window(cs_counter_t *c) {
    cs_window_t out=c->window; c->window=(cs_window_t){.seq=out.seq+1,.quality=CS_VALID};
    c->state=WAIT_A; return out;
}
