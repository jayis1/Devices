#include <stdint.h>
#include "../common/protocol.h"
/* Portable sample loop only; sensor and BLE drivers are TODOs. */
int main(void) {
    uint32_t seq = 0;
    int32_t temperature_c_x100 = 2000;
    char frame[AIRDRY_MAX_FRAME + 1];
    size_t n = airdry_encode_status(frame, sizeof frame, "climate-unprovisioned", ++seq, 2, temperature_c_x100);
    (void)n; /* TODO: SHT31 read/CRC, RH field support, encrypted BLE, watchdog and sleep */
    return 0;
}
