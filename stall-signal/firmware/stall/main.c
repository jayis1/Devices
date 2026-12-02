#include <stdbool.h>
#include <stdint.h>

/* Portable behavior sketch. Hardware/BLE drivers are intentionally absent. */
typedef struct { uint32_t seq; bool contact_valid; bool door_closed; bool service; } stall_sample_t;
typedef enum { STALL_UNKNOWN, STALL_IN_USE, STALL_UNAVAILABLE } stall_state_t;

stall_state_t stall_state(const stall_sample_t *s) {
    if (!s || !s->contact_valid) return STALL_UNKNOWN;
    if (s->service) return STALL_UNAVAILABLE;
    return s->door_closed ? STALL_IN_USE : STALL_UNKNOWN;
}
