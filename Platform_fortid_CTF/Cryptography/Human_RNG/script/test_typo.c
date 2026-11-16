#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include "block_data.h"

static const uint8_t GEN[28] = {
    252, 9, 28, 13, 18, 251, 208, 150, 103, 174, 100, 41, 167, 12,
    247, 56, 117, 119, 233, 127, 181, 100, 121, 147, 176, 74, 58, 197
};

static uint8_t gf_exp[512], gf_log[256], gen_log[28];

void init_gf() {
    int x = 1;
    for (int i = 0; i < 255; i++) {
        gf_exp[i] = x; gf_log[x] = i;
        x <<= 1;
        if (x & 0x100) x ^= 0x11d;
    }
    for (int i = 255; i < 512; i++) gf_exp[i] = gf_exp[i - 255];
    gf_log[0] = 0;
    for (int i = 0; i < 28; i++) gen_log[i] = gf_log[GEN[i]];
}

float score_b0(const uint8_t *data) {
    uint8_t ecc[28] = {0};
    for (int i = 0; i < 15; i++) {
        uint8_t m = data[i] ^ ecc[0];
        memmove(&ecc[0], &ecc[1], 27);
        ecc[27] = 0;
        if (m != 0) {
            int log_m = gf_log[m];
            for (int j = 0; j < 28; j++) ecc[j] ^= gf_exp[log_m + gen_log[j]];
        }
    }
    float score = 0.0f;
    int bit_idx = 0;
    for (int i = 0; i < 15; i++) {
        uint8_t byte_val = data[i];
        for (int k = 7; k >= 0; k--, bit_idx++) {
            uint8_t d_bit = (byte_val >> k) & 1;
            uint8_t key_bit = d_bit ^ B0_MASKS[bit_idx] ^ B0_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * B0_FS[bit_idx];
        }
    }
    for (int i = 0; i < 28; i++) {
        uint8_t byte_val = ecc[i];
        for (int k = 7; k >= 0; k--, bit_idx++) {
            uint8_t d_bit = (byte_val >> k) & 1;
            uint8_t key_bit = d_bit ^ B0_MASKS[bit_idx] ^ B0_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * B0_FS[bit_idx];
        }
    }
    return score;
}

void pack_prefix(const char *p6, uint8_t c6_h, uint8_t *data) {
    data[0] = 0x43; data[1] = 0x44; data[2] = 0x66; data[3] = 0xf7;
    data[4] = 0x27; data[5] = 0x44; data[6] = 0x94; data[7] = 0x47;
    data[8] = 0xb0 | ((p6[0] >> 4) & 0x0f);
    data[9] = ((p6[0] & 0x0f) << 4) | ((p6[1] >> 4) & 0x0f);
    data[10] = ((p6[1] & 0x0f) << 4) | ((p6[2] >> 4) & 0x0f);
    data[11] = ((p6[2] & 0x0f) << 4) | ((p6[3] >> 4) & 0x0f);
    data[12] = ((p6[3] & 0x0f) << 4) | ((p6[4] >> 4) & 0x0f);
    data[13] = ((p6[4] & 0x0f) << 4) | ((p6[5] >> 4) & 0x0f);
    data[14] = ((p6[5] & 0x0f) << 4) | (c6_h & 0x0f);
}

int main() {
    init_gf();
    const char *alpha = "abcdefghijklmnopqrstuvwxyz_";
    uint8_t data[15];
    char p6[7] = "typo_a";
    
    float best_sc = -1e9;
    char best_c5 = ' ';
    uint8_t best_h = 0;
    
    for (int c = 0; c < 26; c++) {
        p6[5] = alpha[c];
        for (uint8_t h = 6; h <= 7; h++) {
            pack_prefix(p6, h, data);
            float sc = score_b0(data);
            if (sc > best_sc) {
                best_sc = sc;
                best_c5 = alpha[c];
                best_h = h;
            }
        }
    }
    printf("Best for typo_: FortID{typo_%c...} (c6_h=0x%x) -> Score = %.2f\n", best_c5, best_h, best_sc);
    return 0;
}
