#include "protocol.h"
#include <string.h>

int np_valid_id(const char *s) {
    size_t i, n;
    if (s == NULL) return 0;
    n = strlen(s);
    if (n == 0 || n > 32) return 0;
    for (i = 0; i < n; ++i) {
        char c = s[i];
        if (!((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') ||
              (c >= '0' && c <= '9') || c == '-' || c == '_')) return 0;
    }
    return 1;
}

int np_valid_light(int brightness, int ttl_s) {
    return brightness >= 0 && brightness <= 30 && ttl_s >= 1 && ttl_s <= 60;
}
