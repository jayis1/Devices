#include <stdint.h>
#include "../common/protocol.h"
/* Portable sampling-loop reference. Replace TODOs with HX711 and BLE SDK calls. */
int main(void) {
    uint32_t seq = 0;
    for (;;) {
        int32_t mass_g = 0; /* TODO: calibrated HX711 reading; reject unstable/out-of-range */
        char frame[AIRDRY_MAX_FRAME + 1];
        size_t n = airdry_encode_status(frame, sizeof frame, "rack-unprovisioned", ++seq, 1, mass_g);
        if (n) { /* TODO: advertise/notify via provisioned encrypted BLE service */ }
        /* TODO: sleep 30 s, watchdog, zero-button state machine */
        break;
    }
    return 0;
}
