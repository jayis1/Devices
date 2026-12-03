#include <stdint.h>
#ifndef FIRSTAID_PROTOCOL_H
#define FIRSTAID_PROTOCOL_H
#define FA_VERSION 1u
#define FA_MAX_PAYLOAD 20u
#define FA_FRAME_SIZE 26u
/* Wire: version, role, seq LE16, kind, payload_len, payload[20], CRC16-CCITT LE. */
typedef struct { uint8_t version, role; uint16_t sequence; uint8_t kind, length; uint8_t payload[FA_MAX_PAYLOAD]; } fa_message_t;
static inline uint16_t fa_crc16(const uint8_t *p, unsigned n) {
  uint16_t crc = 0xffffu;
  for (unsigned i=0; i<n; ++i) { crc ^= (uint16_t)p[i] << 8; for (unsigned b=0;b<8;++b) crc = (crc & 0x8000u) ? (uint16_t)((crc << 1) ^ 0x1021u) : (uint16_t)(crc << 1); }
  return crc;
}
static inline int fa_encode(const fa_message_t *m, uint8_t *out, unsigned cap) {
  if (!m || !out || m->version != FA_VERSION || m->length > FA_MAX_PAYLOAD || cap < 6u+m->length+2u) return -1;
  out[0]=m->version; out[1]=m->role; out[2]=(uint8_t)m->sequence; out[3]=(uint8_t)(m->sequence>>8); out[4]=m->kind; out[5]=m->length;
  for (unsigned i=0;i<m->length;++i) out[6+i]=m->payload[i];
  uint16_t c=fa_crc16(out,6u+m->length); out[6u+m->length]=(uint8_t)c; out[7u+m->length]=(uint8_t)(c>>8); return (int)(8u+m->length);
}
static inline int fa_decode(const uint8_t *in, unsigned n, fa_message_t *m) {
  if (!in || !m || n<8u || in[0]!=FA_VERSION || in[5]>FA_MAX_PAYLOAD || n!=8u+in[5]) return -1;
  uint16_t got=(uint16_t)in[n-2] | ((uint16_t)in[n-1]<<8); if (fa_crc16(in,n-2)!=got) return -2;
  m->version=in[0];m->role=in[1];m->sequence=(uint16_t)in[2]|((uint16_t)in[3]<<8);m->kind=in[4];m->length=in[5];
  for (unsigned i=0; i<m->length; ++i) {
    m->payload[i]=in[6+i];
  }
  return 0;
}
#endif
