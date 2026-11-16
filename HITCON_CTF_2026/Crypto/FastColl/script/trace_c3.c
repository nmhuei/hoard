#define XXH_INLINE_ALL
#include "xxhash.h"
#include <stdio.h>

int main() {
    xxh_u64 acc[8] = {
        0x70b50018656f3edd, 0xc2ba4c5a307c06b1, 0xc511e559c616fc55, 0x168f2face5dda2f4,
        0xfbc544f29f20b479, 0x8010773fd07b4cb2, 0xe8b7546dc00c5ae8, 0x0dd86a26af8d1295
    };
    const xxh_u8* secret = XXH3_kSecret + 11;
    xxh_u64 start = 256 * XXH_PRIME64_1;
    xxh_u64 res = start;
    for (int i=0; i<4; i++) {
        xxh_u64 mixed = XXH3_mix2Accs(acc + 2*i, secret + 16*i);
        res += mixed;
        printf("round %d: mixed=0x%016llx, res=0x%016llx\n", i, (unsigned long long)mixed, (unsigned long long)res);
    }
    printf("final low64 = 0x%016llx\n", (unsigned long long)XXH3_avalanche(res));
    return 0;
}
