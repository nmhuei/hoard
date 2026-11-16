#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include "block_data.h"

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

static inline float score_b3(const uint8_t *data) {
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
    float score = 0.0f;
    int bit_idx = 0;
    for (int i = 0; i < 15; i++) {
        uint8_t byte_val = data[i];
        for (int k = 7; k >= 0; k--, bit_idx++) {
            uint8_t d_bit = (byte_val >> k) & 1;
            uint8_t key_bit = d_bit ^ B3_MASKS[bit_idx] ^ B3_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * B3_FS[bit_idx];
        }
    }
    for (int i = 0; i < 28; i++) {
        uint8_t byte_val = ecc[i];
        for (int k = 7; k >= 0; k--, bit_idx++) {
            uint8_t d_bit = (byte_val >> k) & 1;
            uint8_t key_bit = d_bit ^ B3_MASKS[bit_idx] ^ B3_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * B3_FS[bit_idx];
        }
    }
    return score;
}

static inline void pack_suffix(uint8_t c36_low, const char *s7, uint8_t *data) {
    data[0] = ((c36_low & 0x0f) << 4) | ((s7[0] >> 4) & 0x0f);
    data[1] = ((s7[0] & 0x0f) << 4) | ((s7[1] >> 4) & 0x0f);
    data[2] = ((s7[1] & 0x0f) << 4) | ((s7[2] >> 4) & 0x0f);
    data[3] = ((s7[2] & 0x0f) << 4) | ((s7[3] >> 4) & 0x0f);
    data[4] = ((s7[3] & 0x0f) << 4) | ((s7[4] >> 4) & 0x0f);
    data[5] = ((s7[4] & 0x0f) << 4) | ((s7[5] >> 4) & 0x0f);
    data[6] = ((s7[5] & 0x0f) << 4) | ((s7[6] >> 4) & 0x0f);
    data[7] = ((s7[6] & 0x0f) << 4) | 0x07;
    data[8] = 0xd0;
    data[9] = 0xec; data[10] = 0x11; data[11] = 0xec;
    data[12] = 0x11; data[13] = 0xec; data[14] = 0x11;
}

typedef struct {
    float score;
    char word[8];
} Cand;

int comp_c(const void *a, const void *b) {
    float sa = ((const Cand *)a)->score;
    float sb = ((const Cand *)b)->score;
    if (sb > sa) return 1;
    if (sb < sa) return -1;
    return 0;
}

int main() {
    init_gf();
    FILE *f = fopen("/usr/share/dict/words", "r");
    char line[64];
    Cand top[100];
    int count = 0;
    
    uint8_t data[15];
    // If c36 is '_', c36_low = 0x0f
    uint8_t c36_l = 0x0f;
    
    while (fgets(line, sizeof(line), f)) {
        int len = strcspn(line, "\r\n");
        line[len] = '\0';
        if (len != 7) continue;
        int ok = 1;
        for (int i = 0; i < 7; i++) {
            if (line[i] < 'a' || line[i] > 'z') { ok = 0; break; }
        }
        if (!ok) continue;
        
        pack_suffix(c36_l, line, data);
        float sc = score_b3(data);
        
        if (count < 100) {
            top[count].score = sc;
            strcpy(top[count].word, line);
            count++;
            if (count == 100) qsort(top, 100, sizeof(Cand), comp_c);
        } else if (sc > top[99].score) {
            top[99].score = sc;
            strcpy(top[99].word, line);
            qsort(top, 100, sizeof(Cand), comp_c);
        }
    }
    fclose(f);
    
    qsort(top, count, sizeof(Cand), comp_c);
    printf("Top 20 7-letter words ending flag with preceding '_':\n");
    for (int i = 0; i < (count < 20 ? count : 20); i++) {
        printf("Rank %2d: Score = %6.2f | FortID{..._%s}\n", i + 1, top[i].score, top[i].word);
    }
    return 0;
}
