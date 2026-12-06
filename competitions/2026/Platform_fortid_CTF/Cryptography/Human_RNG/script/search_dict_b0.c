#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>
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

static inline float score_b0(const uint8_t *data) {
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

static inline void pack_prefix(const char *p6, uint8_t c6_h, uint8_t *data) {
    // data 0..7 are constant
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

typedef struct {
    float score;
    char prefix[7];
    uint8_t c6_h;
} Candidate;

int comp_cand(const void *a, const void *b) {
    float sa = ((const Candidate *)a)->score;
    float sb = ((const Candidate *)b)->score;
    if (sb > sa) return 1;
    if (sb < sa) return -1;
    return 0;
}

static Candidate top[200];
static int top_count = 0;

static inline void consider(float sc, const char *p6, uint8_t h) {
    if (sc < 140.0f) return;
    if (top_count < 200) {
        top[top_count].score = sc;
        memcpy(top[top_count].prefix, p6, 6);
        top[top_count].prefix[6] = '\0';
        top[top_count].c6_h = h;
        top_count++;
        if (top_count == 200) qsort(top, 200, sizeof(Candidate), comp_cand);
    } else if (sc > top[199].score) {
        top[199].score = sc;
        memcpy(top[199].prefix, p6, 6);
        top[199].prefix[6] = '\0';
        top[199].c6_h = h;
        qsort(top, 200, sizeof(Candidate), comp_cand);
    }
}

int main() {
    init_gf();
    
    FILE *f = fopen("/usr/share/dict/words", "r");
    if (!f) { printf("Failed to open dictionary\n"); return 1; }
    
    char word[64];
    char **w3 = malloc(2000 * sizeof(char*)); int n3 = 0;
    char **w4 = malloc(5000 * sizeof(char*)); int n4 = 0;
    char **w5 = malloc(10000 * sizeof(char*)); int n5 = 0;
    char **w6 = malloc(15000 * sizeof(char*)); int n6 = 0;
    
    while (fgets(word, sizeof(word), f)) {
        int len = strcspn(word, "\r\n");
        word[len] = '\0';
        // lowercase alpha only
        int ok = 1;
        for (int i = 0; i < len; i++) {
            if (word[i] < 'a' || word[i] > 'z') { ok = 0; break; }
        }
        if (!ok) continue;
        if (len == 3) w3[n3++] = strdup(word);
        else if (len == 4) w4[n4++] = strdup(word);
        else if (len == 5) w5[n5++] = strdup(word);
        else if (len == 6) w6[n6++] = strdup(word);
    }
    fclose(f);
    printf("Loaded: %d len3, %d len4, %d len5, %d len6 words\n", n3, n4, n5, n6);
    
    clock_t t0 = clock();
    uint8_t data[15];
    char p6[7];
    
    // 1. Length 4 words: w + '_' + c1
    const char *alpha = "abcdefghijklmnopqrstuvwxyz_";
    for (int i = 0; i < n4; i++) {
        memcpy(p6, w4[i], 4);
        p6[4] = '_';
        for (int c = 0; c < 26; c++) {
            p6[5] = alpha[c];
            for (uint8_t h = 6; h <= 7; h++) {
                pack_prefix(p6, h, data);
                float sc = score_b0(data);
                consider(sc, p6, h);
            }
        }
    }
    
    // 2. Length 5 words: w + '_'
    for (int i = 0; i < n5; i++) {
        memcpy(p6, w5[i], 5);
        p6[5] = '_';
        for (uint8_t h = 6; h <= 7; h++) {
            pack_prefix(p6, h, data);
            float sc = score_b0(data);
            consider(sc, p6, h);
        }
    }
    
    // 3. Length 6 words: w
    for (int i = 0; i < n6; i++) {
        memcpy(p6, w6[i], 6);
        for (uint8_t h = 6; h <= 7; h++) {
            pack_prefix(p6, h, data);
            float sc = score_b0(data);
            consider(sc, p6, h);
        }
    }
    
    // 4. Length 3 words: w + '_' + c1 + c2
    for (int i = 0; i < n3; i++) {
        memcpy(p6, w3[i], 3);
        p6[3] = '_';
        for (int c1 = 0; c1 < 26; c1++) {
            p6[4] = alpha[c1];
            for (int c2 = 0; c2 < 26; c2++) {
                p6[5] = alpha[c2];
                for (uint8_t h = 6; h <= 7; h++) {
                    pack_prefix(p6, h, data);
                    float sc = score_b0(data);
                    consider(sc, p6, h);
                }
            }
        }
    }
    
    clock_t t1 = clock();
    double elapsed = (double)(t1 - t0) / CLOCKS_PER_SEC;
    printf("Total search time: %.3f seconds!\n", elapsed);
    
    qsort(top, top_count, sizeof(Candidate), comp_cand);
    printf("\nTop 30 candidates for Block 0:\n");
    for (int i = 0; i < (top_count < 30 ? top_count : 30); i++) {
        printf("Rank %2d: Score = %6.2f | FortID{%s...} (c6_h=0x%x)\n", i + 1, top[i].score, top[i].prefix, top[i].c6_h);
    }
    return 0;
}
