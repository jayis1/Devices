#include "protocol.h"
#include <assert.h>
#include <stdio.h>
static void put16(uint8_t *p,uint16_t v){p[0]=(uint8_t)v;p[1]=(uint8_t)(v>>8);}
int main(void){
 uint8_t f[22]={'S','S',1,2,1,0,0,0,1,0,0,0,1,0,0,0,1,0,1,3,0,0};
 put16(f+20,ss_crc16(f,20)); assert(ss_validate(f,22));
 f[19]=4; put16(f+20,ss_crc16(f,20)); assert(!ss_validate(f,22));
 f[19]=0; f[2]=2; put16(f+20,ss_crc16(f,20)); assert(!ss_validate(f,22));
 assert(!ss_validate(f,21)); assert(!ss_validate(NULL,22));
 puts("SunShare protocol tests passed"); return 0;
}
