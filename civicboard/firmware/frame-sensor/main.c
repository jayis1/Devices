#include "../common/protocol.h"
/* Board support must sample VEML7700, debounce reed/button, then call cb_encode. */
int frame_event(uint16_t boot,uint16_t seq,uint8_t kind,uint16_t value,uint8_t *packet){
 return cb_encode(CB_FRAME,boot,seq,kind,value,packet)==CB_PACKET_SIZE;
}
