#include "protocol.h"
#include <assert.h>
#include <string.h>
int main(void) {
    char b[AIRDRY_MAX_FRAME + 1] = {0}; airdry_status_t s = {0};
    size_t n = airdry_encode_status(b, sizeof b, "rack-1", 17, 1, 1234);
    assert(n > 0 && airdry_decode_status(b, n, &s));
    assert(s.seq == 17 && s.kind == 1 && s.value == 1234);
    assert(!airdry_decode_status(b, n - 1, &s));
    strcpy(b, "{\"v\":2,\"id\":\"x\",\"seq\":1,\"kind\":1,\"value\":2}");
    assert(!airdry_decode_status(b, strlen(b), &s));
    strcpy(b, "{\"v\":1,\"id\":\"x\",\"seq\":1,\"kind\":1,\"value\":-1}");
    assert(!airdry_decode_status(b, strlen(b), &s));
    assert(airdry_encode_status(b, 4, "rack", 1, 1, 10) == 0);
    return 0;
}
