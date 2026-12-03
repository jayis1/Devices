#include "protocol.h"

static uint16_t crc16(const uint8_t *p, size_t n) {
    uint16_t c = 0xffff;
    for (size_t i = 0; i < n; ++i) {
        c ^= (uint16_t)p[i] << 8;
        for (unsigned b = 0; b < 8; ++b) c = (c & 0x8000) ? (uint16_t)((c << 1) ^ 0x1021) : (uint16_t)(c << 1);
    }
    return c;
}
int aq_validate(const uint8_t *f, size_t n) {
    if (!f || n != 26 || f[0] != 'A' || f[1] != 'Q' || f[2] != 1) return 0;
    uint16_t got = (uint16_t)f[24] | ((uint16_t)f[25] << 8);
    if (got != crc16(f, 24)) return 0;
    uint16_t co2 = (uint16_t)f[18] | ((uint16_t)f[19] << 8);
    int16_t temp = (int16_t)((uint16_t)f[20] | ((uint16_t)f[21] << 8));
    uint16_t rh = (uint16_t)f[22] | ((uint16_t)f[23] << 8);
    return co2 >= 250 && co2 <= 10000 && temp >= -2000 && temp <= 6000 && rh <= 10000;
}
