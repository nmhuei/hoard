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
    
    // Evaluate score over 344 bits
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

static const char ALPHABET[] = "abcdefghijklmnopqrstuvwxyz_";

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

int main() {
    init_gf();
    
    uint8_t data[15] = {0x43, 0x44, 0x66, 0xf7, 0x27, 0x44, 0x94, 0x47, 0, 0, 0, 0, 0, 0, 0};
    
    // c0 = 't', c1 = 'r'
    char c0 = 't';
    char c1 = 'r';
    
    data[8] = 0xb0 | ((c0 >> 4) & 0x0f);
    data[9] = ((c0 & 0x0f) << 4) | ((c1 >> 4) & 0x0f);
    
    Candidate top[100];
    int top_count = 0;
    
    printf("Starting brute-force search over 1,062,882 combinations of (c2, c3, c4, c5, c6_h)...\n");
    clock_t t0 = clock();
    
    int A = strlen(ALPHABET);
    for (int i2 = 0; i2 < A; i2++) {
        char c2 = ALPHABET[i2];
        data[10] = ((c1 & 0x0f) << 4) | ((c2 >> 4) & 0x0f);
        for (int i3 = 0; i3 < A; i3++) {
            char c3 = ALPHABET[i3];
            data[11] = ((c2 & 0x0f) << 4) | ((c3 >> 4) & 0x0f);
            for (int i4 = 0; i4 < A; i4++) {
                char c4 = ALPHABET[i4];
                data[12] = ((c3 & 0x0f) << 4) | ((c4 >> 4) & 0x0f);
                for (int i5 = 0; i5 < A; i5++) {
                    char c5 = ALPHABET[i5];
                    data[13] = ((c4 & 0x0f) << 4) | ((c5 >> 4) & 0x0f);
                    for (int h = 6; h <= 7; h++) {
                        data[14] = ((c5 & 0x0f) << 4) | (h & 0x0f);
                        float sc = score_b0(data);
                        if (sc > 165.0f) {
                            if (top_count < 100) {
                                top[top_count].score = sc;
                                top[top_count].prefix[0] = c0;
                                top[top_count].prefix[1] = c1;
                                top[top_count].prefix[2] = c2;
                                top[top_count].prefix[3] = c3;
                                top[top_count].prefix[4] = c4;
                                top[top_count].prefix[5] = c5;
                                top[top_count].prefix[6] = '\0';
                                top[top_count].c6_h = h;
                                top_count++;
                                if (top_count == 100) {
                                    qsort(top, 100, sizeof(Candidate), comp_cand);
                                }
                            } else if (sc > top[99].score) {
                                top[99].score = sc;
                                top[99].prefix[0] = c0;
                                top[99].prefix[1] = c1;
                                top[99].prefix[2] = c2;
                                top[99].prefix[3] = c3;
                                top[top_count-1].prefix[4] = c4;
                                top[top_count-1].prefix[5] = c5;
                                top[99].prefix[6] = '\0';
                                top[99].c6_h = h;
                                qsort(top, 100, sizeof(Candidate), comp_cand);
                            }
                        }
                    }
                }
            }
        }
    }
    
    clock_t t1 = clock();
    double elapsed = (double)(t1 - t0) / CLOCKS_PER_SEC;
    printf("Search completed in %.3f seconds (%.0f tests/sec)!\n", elapsed, 1062882.0 / elapsed);
    
    qsort(top, top_count, sizeof(Candidate), comp_cand);
    printf("\nTop 20 candidates for Block 0:\n");
    for (int i = 0; i < (top_count < 20 ? top_count : 20); i++) {
        printf("Rank %2d: Score = %6.2f | FortID{%s...} (c6_h=0x%x)\n", i + 1, top[i].score, top[i].prefix, top[i].c6_h);
    }
    return 0;
}
