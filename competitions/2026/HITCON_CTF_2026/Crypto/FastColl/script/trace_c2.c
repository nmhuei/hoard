#define XXH_INLINE_ALL
#include "xxhash.h"
#include <stdio.h>
#include <string.h>

int main() {
    unsigned char msg[256];
    memset(msg, 'A', sizeof(msg));
    
    xxh_u64 acc[8] = XXH3_INIT_ACC;
    XXH3_hashLong_internal_loop(acc, msg, 256, XXH3_kSecret, sizeof(XXH3_kSecret), XXH3_accumulate, XXH3_scrambleAcc);
    for(int i=0; i<8; i++) {
        printf("acc[%d] = 0x%016llx\n", i, (unsigned long long)acc[i]);
    }
    
    XXH128_hash_t h = XXH3_finalizeLong_128b(acc, XXH3_kSecret, sizeof(XXH3_kSecret), 256);
    printf("low64 = 0x%016llx, high64 = 0x%016llx\n", (unsigned long long)h.low64, (unsigned long long)h.high64);
    return 0;
}
