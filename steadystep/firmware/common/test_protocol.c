#include "protocol.h"
#include <assert.h>
#include <string.h>
int main(void) {
    const uint8_t good[] = "{\"v\":1,\"kind\":\"marker\"}";
    const uint8_t bad[] = "[bad]";
    uint8_t huge[SS_MAX_PAYLOAD + 1u]; memset(huge, 'x', sizeof huge);
    assert(ss_payload_valid(good, sizeof good - 1u));
    assert(!ss_payload_valid(bad, sizeof bad - 1u));
    assert(!ss_payload_valid(NULL, 4));
    assert(!ss_payload_valid(huge, sizeof huge));
    return 0;
}
