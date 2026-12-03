#include "protocol.h"
uint16_t cb_crc16(const uint8_t *d, size_t n) {
 uint16_t c=0xffffu;
 for(size_t i=0;i<n;i++){ c^=(uint16_t)((uint16_t)d[i]<<8); for(unsigned b=0;b<8;b++){ uint32_t shifted=(uint32_t)c<<1; if(c&0x8000u) shifted^=0x1021u; c=(uint16_t)shifted; } }
 return c;
}
static void put16(uint8_t *p,uint16_t v){p[0]=(uint8_t)v;p[1]=(uint8_t)(v>>8);}
static uint16_t get16(const uint8_t *p){return (uint16_t)p[0]|((uint16_t)p[1]<<8);}
size_t cb_encode(uint8_t role,uint16_t boot,uint16_t seq,uint8_t event,uint16_t value,uint8_t out[CB_PACKET_SIZE]){
 if(!out || (role!=CB_FRAME && role!=CB_PUCK) || event<CB_HEARTBEAT || event>CB_ATTENTION) return 0;
 out[0]=1;out[1]=role;put16(out+2,boot);put16(out+4,seq);out[6]=event;put16(out+7,value);put16(out+9,cb_crc16(out,9));out[11]=0;return CB_PACKET_SIZE;
}
int cb_decode(const uint8_t *b,size_t n,uint8_t *r,uint16_t *boot,uint16_t *seq,uint8_t *e,uint16_t *v){
 if(!b||n!=CB_PACKET_SIZE||!r||!boot||!seq||!e||!v||b[0]!=1||(b[1]!=CB_FRAME&&b[1]!=CB_PUCK)||b[6]<CB_HEARTBEAT||b[6]>CB_ATTENTION||b[11]!=0||get16(b+9)!=cb_crc16(b,9)) return 0;
 *r=b[1];*boot=get16(b+2);*seq=get16(b+4);*e=b[6];*v=get16(b+7);return 1;
}
