#include "event.h"
#include <assert.h>
#include <string.h>
int main(void){ entrydry_event_t e; const char *ok="{\"v\":1,\"node\":\"mat-01\",\"seq\":42,\"ts\":1730000000,\"kind\":\"mat_sample\",\"value\":0.31,\"unit\":\"relative\"}"; assert(entrydry_parse(ok,strlen(ok),&e)==0&&e.seq==42); assert(entrydry_parse(ok,513,&e)!=0); assert(entrydry_parse("{}",2,&e)!=0); const char *bad="{\"v\":2,\"node\":\"a\",\"seq\":1,\"ts\":1,\"kind\":\"door_open\",\"value\":0,\"unit\":\"bool\"}"; assert(entrydry_parse(bad,strlen(bad),&e)!=0); const char *oor="{\"v\":1,\"node\":\"a\",\"seq\":1,\"ts\":1,\"kind\":\"mat_sample\",\"value\":2,\"unit\":\"relative\"}"; assert(entrydry_parse(oor,strlen(oor),&e)!=0); return 0; }
