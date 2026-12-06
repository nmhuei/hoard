#define XXH_INLINE_ALL
#include "xxhash.h"
#include <stdio.h>
#include <string.h>

int main() {
    unsigned char msg[256];
    memset(msg, 'A', sizeof(msg));
    XXH128_hash_t h = XXH3_128bits_withSeed(msg, sizeof(msg), 0);
    printf("C hash: %016llx%016llx\n", (unsigned long long)h.high64, (unsigned long long)h.low64);
    return 0;
}
