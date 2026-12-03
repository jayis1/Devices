#include <assert.h>
#include <string.h>
#include "protocol.h"
int main(void) {
  fa_message_t a={.version=FA_VERSION,.role=2,.sequence=513,.kind=1,.length=3,.payload={4,5,6}}, b={0};
  uint8_t wire[FA_FRAME_SIZE]; int n=fa_encode(&a,wire,sizeof wire); assert(n==11); assert(fa_decode(wire,(unsigned)n,&b)==0); assert(b.sequence==513 && b.length==3 && b.payload[2]==6);
  wire[n-1]^=1; assert(fa_decode(wire,(unsigned)n,&b)==-2); assert(fa_encode(&a,wire,2)==-1); return 0;
}
