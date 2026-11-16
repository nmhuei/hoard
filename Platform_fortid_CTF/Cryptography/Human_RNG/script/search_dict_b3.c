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
    data[7] = ((s7[6] & 0x0f) << 4) | 0x07; // '}' high nibble is 7
    data[8] = 0xd0; // ('}' low nibble is b, terminator 0000 -> 0xb0? Wait! In ASCII '}' is 0x7d!)
    // Wait! Let's check: '}' is 0x7d!
    // '}' >> 4 is 7.
    // '}' & 0x0f is 0xd!
    // terminator is 0x0 (4 bits).
    // So byte 8 is (0xd << 4) | 0x0 = 0xd0! Exactly 0xd0!
    data[9] = 0xec; data[10] = 0x11; data[11] = 0xec;
    data[12] = 0x11; data[13] = 0xec; data[14] = 0x11;
}

typedef struct {
    float score;
    char suffix[8];
    uint8_t c36_low;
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

static inline void consider(float sc, uint8_t c36_l, const char *s7) {
    if (sc < 160.0f) return;
    if (top_count < 200) {
        top[top_count].score = sc;
        memcpy(top[top_count].suffix, s7, 7);
        top[top_count].suffix[7] = '\0';
        top[top_count].c36_low = c36_l;
        top_count++;
        if (top_count == 200) qsort(top, 200, sizeof(Candidate), comp_cand);
    } else if (sc > top[199].score) {
        top[199].score = sc;
        memcpy(top[199].suffix, s7, 7);
        top[199].suffix[7] = '\0';
        top[199].c36_low = c36_l;
        qsort(top, 200, sizeof(Candidate), comp_cand);
    }
}

int main() {
    init_gf();
    
    FILE *f = fopen("/usr/share/dict/words", "r");
    if (!f) { printf("Failed to open dictionary\n"); return 1; }
    
    char word[64];
    char **w4 = malloc(5000 * sizeof(char*)); int n4 = 0;
    char **w5 = malloc(10000 * sizeof(char*)); int n5 = 0;
    char **w6 = malloc(15000 * sizeof(char*)); int n6 = 0;
    char **w7 = malloc(15000 * sizeof(char*)); int n7 = 0;
    
    while (fgets(word, sizeof(word), f)) {
        int len = strcspn(word, "\r\n");
        word[len] = '\0';
        int ok = 1;
        for (int i = 0; i < len; i++) {
            if (word[i] < 'a' || word[i] > 'z') { ok = 0; break; }
        }
        if (!ok) continue;
        if (len == 4) w4[n4++] = strdup(word);
        else if (len == 5) w5[n5++] = strdup(word);
        else if (len == 6) w6[n6++] = strdup(word);
        else if (len == 7) w7[n7++] = strdup(word);
    }
    fclose(f);
    printf("Loaded: %d len4, %d len5, %d len6, %d len7 words\n", n4, n5, n6, n7);
    
    clock_t t0 = clock();
    uint8_t data[15];
    char s7[8];
    const char *alpha = "abcdefghijklmnopqrstuvwxyz_";
    
    // Test 1: 7-letter words: s7 = w7
    for (int i = 0; i < n7; i++) {
        memcpy(s7, w7[i], 7);
        for (uint8_t c36_l = 0; c36_l < 16; c36_l++) {
            pack_suffix(c36_l, s7, data);
            float sc = score_b3(data);
            consider(sc, c36_l, s7);
        }
    }
    
    // Test 2: '_' + 6-letter word: s7 = '_' + w6
    for (int i = 0; i < n6; i++) {
        s7[0] = '_';
        memcpy(s7 + 1, w6[i], 6);
        for (uint8_t c36_l = 0; c36_l < 16; c36_l++) {
            pack_suffix(c36_l, s7, data);
            float sc = score_b3(data);
            consider(sc, c36_l, s7);
        }
    }
    
    // Test 3: c + '_' + 5-letter word: s7 = c + '_' + w5
    for (int i = 0; i < n5; i++) {
        s7[1] = '_';
        memcpy(s7 + 2, w5[i], 5);
        for (int c = 0; c < 26; c++) {
            s7[0] = alpha[c];
            for (uint8_t c36_l = 0; c36_l < 16; c36_l++) {
                pack_suffix(c36_l, s7, data);
                float sc = score_b3(data);
                consider(sc, c36_l, s7);
            }
        }
    }
    
    // Test 4: c1 + c2 + '_' + 4-letter word: s7 = c1 + c2 + '_' + w4
    // We already know from raw that the end is likely 'verb' or 'orb'!
    // Let's test all w4!
    for (int i = 0; i < n4; i++) {
        s7[2] = '_';
        memcpy(s7 + 3, w4[i], 4);
        for (int c1 = 0; c1 < 26; c1++) {
            s7[0] = alpha[c1];
            for (int c2 = 0; c2 < 26; c2++) {
                s7[1] = alpha[c2];
                for (uint8_t c36_l = 0; c36_l < 16; c36_l++) {
                    pack_suffix(c36_l, s7, data);
                    float sc = score_b3(data);
                    consider(sc, c36_l, s7);
                }
            }
        }
    }
    
    clock_t t1 = clock();
    double elapsed = (double)(t1 - t0) / CLOCKS_PER_SEC;
    printf("Total search time: %.3f seconds!\n", elapsed);
    
    qsort(top, top_count, sizeof(Candidate), comp_cand);
    printf("\nTop 30 candidates for Block 3:\n");
    for (int i = 0; i < (top_count < 30 ? top_count : 30); i++) {
        printf("Rank %2d: Score = %6.2f | FortID{...%s} (c36_l=0x%x)\n", i + 1, top[i].score, top[i].suffix, top[i].c36_low);
    }
    return 0;
}
