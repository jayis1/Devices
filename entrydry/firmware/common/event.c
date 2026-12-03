#include "event.h"
#include <ctype.h>
#include <stdlib.h>
#include <string.h>
#define MAX_MSG 512
static int field(const char *s, const char *key, const char **v) {
 char needle[32]; size_t n=strlen(key); if(n+3>=sizeof needle) return 0;
 needle[0]='"'; memcpy(needle+1,key,n); needle[n+1]='"'; needle[n+2]=':'; needle[n+3]='\0';
 const char *p=strstr(s,needle); if(!p) return 0; *v=p+n+3; while(isspace((unsigned char)**v)) ++*v; return 1;
}
static int number(const char *s,const char *key,double *out) { const char *p; if(!field(s,key,&p)) return 0; char *end; *out=strtod(p,&end); return end!=p && *out==*out && *out!=1.0/0.0 && *out!=-1.0/0.0; }
static int string(const char *s,const char *key,char *dst,size_t cap) { const char *p; if(!field(s,key,&p)||*p!='"') return 0; ++p; size_t i=0; while(*p&&*p!='"'&&i+1<cap){ if((unsigned char)*p<32||*p=='\\') return 0; dst[i++]=*p++; } if(*p!='"') return 0; dst[i]='\0'; return i>0; }
int entrydry_parse(const char *s,size_t len,entrydry_event_t *o) {
 if(!s||!o||len==0||len>MAX_MSG||memchr(s,'\0',len)) return -1;
 memset(o,0,sizeof *o); double x;
 if(!number(s,"v",&x)||x!=1||!number(s,"seq",&x)||x<0||x>4294967295.0) return -1;
 o->seq=(uint32_t)x;
 if(!number(s,"ts",&x)||x<0||x>4294967295.0) return -1;
 o->ts=(uint32_t)x;
 if(!string(s,"node",o->node,sizeof o->node)||!string(s,"kind",o->kind,sizeof o->kind)) return -1;
 if(!strcmp(o->kind,"mat_sample")||!strcmp(o->kind,"door_open")||!strcmp(o->kind,"battery")) { if(!number(s,"value",&o->value)||!string(s,"unit",o->unit,sizeof o->unit)) return -1; o->has_value=1; }
 else if(strcmp(o->kind,"staff_checkin")) return -1;
 if(!strcmp(o->kind,"mat_sample")&&(o->value<0||o->value>1||strcmp(o->unit,"relative"))) return -1;
 if(!strcmp(o->kind,"door_open")&&( (o->value!=0&&o->value!=1)||strcmp(o->unit,"bool"))) return -1;
 if(!strcmp(o->kind,"battery")&&(o->value<0||o->value>6000||strcmp(o->unit,"mV"))) return -1;
 return 0;
}
