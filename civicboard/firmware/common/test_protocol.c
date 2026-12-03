#include "protocol.h"
#include <assert.h>
int main(void){
 uint8_t b[CB_PACKET_SIZE],role,event; uint16_t boot,seq,value;
 assert(cb_encode(CB_FRAME,7,9,CB_LUX,321,b)==CB_PACKET_SIZE);
 assert(cb_decode(b,CB_PACKET_SIZE,&role,&boot,&seq,&event,&value));
 assert(role==CB_FRAME && boot==7 && seq==9 && event==CB_LUX && value==321);
 b[7]^=1; assert(!cb_decode(b,CB_PACKET_SIZE,&role,&boot,&seq,&event,&value));
 assert(!cb_decode(b,CB_PACKET_SIZE-1,&role,&boot,&seq,&event,&value));
 return 0;
}
