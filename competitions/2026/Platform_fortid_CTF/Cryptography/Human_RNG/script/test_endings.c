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

static inline void pack_b3(char c36, const char *s7, uint8_t *data) {
    data[0] = ((c36 & 0x0f) << 4) | ((s7[0] >> 4) & 0x0f);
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
    char text[9]; // c36 + s7
} Cand;

int comp_c(const void *a, const void *b) {
    float sa = ((const Cand *)a)->score;
    float sb = ((const Cand *)b)->score;
    if (sb > sa) return 1;
    if (sb < sa) return -1;
    return 0;
}

static Cand top[100];
static int count = 0;

static inline void consider(float sc, char c36, const char *s7) {
    if (sc < 185.0f) return;
    if (count < 100) {
        top[count].score = sc;
        top[count].text[0] = c36;
        memcpy(top[count].text + 1, s7, 7);
        top[count].text[8] = '\0';
        count++;
        if (count == 100) qsort(top, 100, sizeof(Cand), comp_c);
    } else if (sc > top[99].score) {
        top[99].score = sc;
        top[99].text[0] = c36;
        memcpy(top[99].text + 1, s7, 7);
        top[99].text[8] = '\0';
        qsort(top, 100, sizeof(Cand), comp_c);
    }
}

int main() {
    init_gf();
    FILE *f = fopen("/usr/share/dict/words", "r");
    char line[64];
    char **words = malloc(65000 * sizeof(char*));
    int nwords = 0;
    while (fgets(line, sizeof(line), f)) {
        int len = strcspn(line, "\r\n");
        line[len] = '\0';
        int ok = 1;
        for (int i = 0; i < len; i++) {
            if (line[i] < 'a' || line[i] > 'z') { ok = 0; break; }
        }
        if (ok && len >= 2 && len <= 10) words[nwords++] = strdup(line);
    }
    fclose(f);
    printf("Loaded %d words\n", nwords);
    
    uint8_t data[15];
    char s7[8];
    const char *alpha = "abcdefghijklmnopqrstuvwxyz_";
    
    // We want to test all candidate endings c36..c43:
    // Case A: ..._ + w6 (c36 = '_', s7 = '_' + w6 -> wait, c36='_', s7 = w6? No, c36 is 1 char, s7 is 7 chars. Total = 8 chars.)
    // If last word is length 6: c36 in alpha, c37 = '_', c38..c43 = w6
    for (int i = 0; i < nwords; i++) {
        if (strlen(words[i]) == 6) {
            s7[0] = '_';
            memcpy(s7 + 1, words[i], 6);
            for (int c = 0; c < 27; c++) {
                char c36 = alpha[c];
                pack_b3(c36, s7, data);
                consider(score_b3(data), c36, s7);
            }
        }
    }
    
    // Case B: last word is length 5: c36 in alpha, c37 in alpha, c38 = '_', c39..c43 = w5
    for (int i = 0; i < nwords; i++) {
        if (strlen(words[i]) == 5) {
            s7[1] = '_';
            memcpy(s7 + 2, words[i], 5);
            for (int c1 = 0; c1 < 27; c1++) {
                char c36 = alpha[c1];
                for (int c2 = 0; c2 < 27; c2++) {
                    s7[0] = alpha[c2];
                    pack_b3(c36, s7, data);
                    consider(score_b3(data), c36, s7);
                }
            }
        }
    }
    
    // Case C: last word is length 4: c36 in alpha, c37 in alpha, c38 in alpha, c39 = '_', c40..c43 = w4
    // Only test if w4 is plausible (e.g. starts with v/w/o/u/t/b/c/d/e)
    for (int i = 0; i < nwords; i++) {
        if (strlen(words[i]) == 4) {
            s7[2] = '_';
            memcpy(s7 + 3, words[i], 4);
            // c36, c37, s7[0], s7[1]
            // We know raw[36..38] was '[uD' -> close to '_ad', '_un', 'and', 'end', 'the', etc.
            // Let's test all c36 in alpha, and s7[0..1]
            for (int c1 = 0; c1 < 27; c1++) {
                char c36 = alpha[c1];
                for (int c2 = 0; c2 < 27; c2++) {
                    s7[0] = alpha[c2];
                    for (int c3 = 0; c3 < 27; c3++) {
                        s7[1] = alpha[c3];
                        pack_b3(c36, s7, data);
                        consider(score_b3(data), c36, s7);
                    }
                }
            }
        }
    }
    
    qsort(top, count, sizeof(Cand), comp_c);
    printf("Top 20 candidates for ending (c36..c43):\n");
    for (int i = 0; i < (count < 20 ? count : 20); i++) {
        printf("Rank %2d: Score = %6.2f | FortID{...%s}\n", i + 1, top[i].score, top[i].text);
    }
    return 0;
}
