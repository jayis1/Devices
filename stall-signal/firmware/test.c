#include <assert.h>
#include "stall/main.c"
#include "common/protocol.h"
int main(void) {
 assert(ss_frame_length_ok(256)); assert(!ss_frame_length_ok(257));
 assert(ss_sequence_newer(4, 3)); assert(!ss_sequence_newer(3, 3));
 stall_sample_t x = {1, true, true, false}; assert(stall_state(&x) == STALL_IN_USE);
 x.contact_valid = false; assert(stall_state(&x) == STALL_UNKNOWN);
 x.contact_valid = true; x.service = true; assert(stall_state(&x) == STALL_UNAVAILABLE);
 return 0;
}
