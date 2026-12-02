#include "protocol.h"
uint16_t ss_crc16(const uint8_t *p, size_t n) {
 uint16_t crc=0xffffu;
 if (!p && n) return 0;
 for(size_t i=0;i<n;i++){ crc^=(uint16_t)p[i]<<8; for(unsigned b=0;b<8;b++) crc=(crc&0x8000u)?(uint16_t)((crc<<1)^0x1021u):(uint16_t)(crc<<1); }
 return crc;
}
int ss_validate(const uint8_t *f, size_t n) {
 if(!f || n<22u || n>SS_MAX_FRAME || f[0]!='S' || f[1]!='S' || f[2]!=SS_VERSION) return 0;
 uint8_t kind=f[3], payload=f[18];
 if ((kind==1u && payload!=5u) || (kind==2u && payload!=1u) || (kind!=1u && kind!=2u)) return 0;
 if(n != (size_t)21u+payload) return 0;
 uint16_t got=(uint16_t)f[n-2] | ((uint16_t)f[n-1]<<8);
 if(ss_crc16(f,n-2)!=got) return 0;
 if(kind==1u){ uint16_t panel=(uint16_t)f[19]|((uint16_t)f[20]<<8); uint16_t batt=(uint16_t)f[21]|((uint16_t)f[22]<<8); if(panel>60000u || batt>6000u || f[23]>3u) return 0; }
 if(kind==2u && (f[19]&0xfcu)) return 0;
 return 1;
}
