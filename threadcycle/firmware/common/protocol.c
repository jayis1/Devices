#include <stdint.h>
#include <stddef.h>

#define TC_SCHEMA 1u
#define TC_MAX_PACKET 512u
#define TC_NODE_ID_MAX 24u

typedef enum { TC_INTAKE = 1, TC_BIN = 2, TC_HEALTH = 3 } tc_kind_t;
typedef struct {
    uint8_t schema;
    char node_id[TC_NODE_ID_MAX + 1];
    char boot_id[17];
    uint32_t seq;
    tc_kind_t kind;
    int32_t value; /* milligrams are not used; mass_g or distance_mm per kind */
} tc_record_t;

/* Platform adapter must encode bounded JSON and reject out-of-range values. */
int tc_record_valid(const tc_record_t *r) {
    if (!r || r->schema != TC_SCHEMA || r->seq == 0) return 0;
    if (r->kind < TC_INTAKE || r->kind > TC_HEALTH) return 0;
    if (r->kind == TC_INTAKE && (r->value < 0 || r->value > 5000)) return 0;
    if (r->kind == TC_BIN && (r->value < 0 || r->value > 2000)) return 0;
    return r->node_id[0] != '\0' && r->boot_id[0] != '\0';
}
