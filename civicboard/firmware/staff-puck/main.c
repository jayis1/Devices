#include "../common/protocol.h"
/* Board support must debounce physical buttons and advertise encoded event. */
int puck_event(uint16_t boot,uint16_t seq,int attention,uint8_t *packet){
 return cb_encode(CB_PUCK,boot,seq,attention?CB_ATTENTION:CB_REVIEWED,0,packet)==CB_PACKET_SIZE;
}
