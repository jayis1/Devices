#include "common/event.h"
#include <assert.h>
int main(void) {
  fs_event ok={1,FS_WEIGHT,1200,1}; assert(fs_validate(&ok));
  fs_event badver={2,FS_WEIGHT,1200,1}; assert(!fs_validate(&badver));
  fs_event badkind={1,(fs_kind)9,0,1}; assert(!fs_validate(&badkind));
  fs_event out={1,FS_WEIGHT,100001,1}; assert(!fs_validate(&out));
  fs_event maxseq={1,FS_WEIGHT,0,UINT32_MAX}; assert(fs_validate(&maxseq));
  return 0;
}
