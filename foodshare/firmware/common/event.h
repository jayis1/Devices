#ifndef FOODSHARE_EVENT_H
#define FOODSHARE_EVENT_H
#include <stdint.h>
typedef enum { FS_WEIGHT=1, FS_CHECKIN=2 } fs_kind;
typedef struct { uint8_t version; fs_kind kind; int32_t weight_g; uint32_t sequence; } fs_event;
int fs_validate(const fs_event *e);
#endif
