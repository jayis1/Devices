#include <stdint.h>
#include "../common/protocol.h"
/* Portable cabinet event constructor; GPIO, debounce and BLE driver supplied by target SDK. */
int cabinet_event(uint16_t sequence, uint8_t open, uint8_t *frame, unsigned cap) {
  fa_message_t m={.version=FA_VERSION,.role=2,.sequence=sequence,.kind=open?1:2,.length=open?0:1,.payload={0}};
  if (!open) m.payload[0]=0; /* explicit local check-in, not inferred occupancy */
  return fa_encode(&m,frame,cap);
}
