#include <stdio.h>
#include <stdint.h>
#include <string.h>

static const uint8_t GEN[28] = {
    252, 9, 28, 13, 18, 251, 208, 150, 103, 174, 100, 41, 167, 12,
    247, 56, 117, 119, 233, 127, 181, 100, 121, 147, 176, 74, 58, 197
};

static uint8_t gf_exp[512];
static uint8_t gf_log[256];
static uint8_t gen_log[28];

void init_gf() {
    int x = 1;
    for (int i = 0; i < 255; i++) {
        gf_exp[i] = x;
        gf_log[x] = i;
        x <<= 1;
        if (x & 0x100) x ^= 0x11d;
    }
    for (int i = 255; i < 512; i++) {
        gf_exp[i] = gf_exp[i - 255];
    }
    gf_log[0] = 0;
    for (int i = 0; i < 28; i++) {
        gen_log[i] = gf_log[GEN[i]];
    }
}

void rs_encode(const uint8_t *data, uint8_t *out) {
    uint8_t ecc[28] = {0};
    for (int i = 0; i < 15; i++) {
        uint8_t m = data[i] ^ ecc[0];
        memmove(&ecc[0], &ecc[1], 27);
        ecc[27] = 0;
        if (m != 0) {
            int log_m = gf_log[m];
            for (int j = 0; j < 28; j++) {
                ecc[j] ^= gf_exp[log_m + gen_log[j]];
            }
        }
    }
    memcpy(out, data, 15);
    memcpy(out + 15, ecc, 28);
}

int main() {
    init_gf();
    uint8_t test_data[15] = {0x43, 0x44, 0x66, 0xf7, 0x27, 0x44, 0x94, 0x47, 0xb7, 0x47, 0x26, 0x17, 0x95, 0xf7, 0x66};
    uint8_t out[43];
    rs_encode(test_data, out);
    printf("C output: ");
    for (int i = 0; i < 43; i++) printf("%02x ", out[i]);
    printf("\n");
    return 0;
}
