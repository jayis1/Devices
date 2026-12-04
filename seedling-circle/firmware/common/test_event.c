#include "event.h"
#include <assert.h>
int main(void) {
    sc_event e = {.version=1,.node_id="tray-1",.boot_id="boot-a",.kind="tray_weight",.type=SC_TRAY_WEIGHT,.has_weight=1,.weight_g=1200};
    assert(sc_validate(&e)); e.weight_g=100001; assert(!sc_validate(&e));
    e.type=SC_HANDOFF; e.action=SC_TAKEN; assert(sc_validate(&e)); e.action=0; assert(!sc_validate(&e));
    e.type=SC_AMBIENT; e.has_temp=1; e.temp_c=22.5f; assert(sc_validate(&e)); e.temp_c=90; assert(!sc_validate(&e));
    e.node_id=""; assert(!sc_validate(&e)); return 0;
}
