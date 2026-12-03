#include <stdint.h>
#include "../common/protocol.h"
/* Hub-side bounded frame validation; radio, queue persistence and display are platform work. */
int hub_accept_event(const uint8_t *frame, unsigned length, fa_message_t *event) {
  if (fa_decode(frame,length,event)!=0) return -1;
  if (event->role!=2u && event->role!=3u) return -2;
  return 0;
}
