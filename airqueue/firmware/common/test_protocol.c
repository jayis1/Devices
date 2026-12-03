#include "protocol.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static uint16_t crc16(const uint8_t *p, size_t n) {
    uint16_t c = 0xffff;
    for (size_t i = 0; i < n; ++i) {
        c ^= (uint16_t)p[i] << 8;
        for (unsigned b = 0; b < 8; ++b)
            c = (c & 0x8000) ? (uint16_t)((c << 1) ^ 0x1021) : (uint16_t)(c << 1);
    }
    return c;
}

int main(void) {
    uint8_t f[26] = {'A','Q',1};
    f[18] = 0x58; f[19] = 0x02; /* 600 ppm */
    f[20] = 0xD0; f[21] = 0x07; /* 20.00 C */
    f[22] = 0x10; f[23] = 0x27; /* 100.00% RH */
    uint16_t crc = crc16(f, 24);
    f[24] = (uint8_t)crc; f[25] = (uint8_t)(crc >> 8);
    assert(aq_validate(f, sizeof f));
    assert(!aq_validate(f, sizeof f - 1));
    assert(!aq_validate(f, sizeof f + 1));
    f[2] = 2; assert(!aq_validate(f, sizeof f)); f[2] = 1;
    f[18] ^= 1; assert(!aq_validate(f, sizeof f)); f[18] ^= 1;
    crc = crc16(f, 24); f[24] = (uint8_t)crc; f[25] = (uint8_t)(crc >> 8);
    f[19] = 0xff; f[18] = 0xff; /* out-of-range CO2 with valid CRC */
    crc = crc16(f, 24); f[24] = (uint8_t)crc; f[25] = (uint8_t)(crc >> 8);
    assert(!aq_validate(f, sizeof f));
    puts("protocol validator tests passed");
    return 0;
}
