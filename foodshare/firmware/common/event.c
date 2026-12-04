#include <stdint.h>
#include <stddef.h>

typedef enum { FS_WEIGHT=1, FS_CHECKIN=2 } fs_kind;
typedef struct { uint8_t version; fs_kind kind; int32_t weight_g; uint32_t sequence; } fs_event;
int fs_validate(const fs_event *e) {
  if (!e || e->version != 1) return 0;
  if (e->kind == FS_WEIGHT) return e->weight_g >= -100000 && e->weight_g <= 100000;
  if (e->kind == FS_CHECKIN) return e->weight_g == 0;
  return 0;
}
