#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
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

typedef struct {
    float score;
    char word[32];
    char p6[7];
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
    char **t_words = malloc(5000 * sizeof(char*));
    int nt = 0;
    while (fgets(line, sizeof(line), f)) {
        int len = strcspn(line, "\r\n");
        line[len] = '\0';
        if (len >= 2 && len <= 6 && line[0] == 't') {
            int ok = 1;
            for (int i = 0; i < len; i++) if (line[i] < 'a' || line[i] > 'z') ok = 0;
            if (ok) t_words[nt++] = strdup(line);
        }
    }
    fclose(f);
    printf("Loaded %d t-words\n", nt);
    
    Cand top[100];
    int count = 0;
    uint8_t data[15];
    char p6[7];
    const char *alpha = "abcdefghijklmnopqrstuvwxyz_";
    
    for (int i = 0; i < nt; i++) {
        char *w = t_words[i];
        int L = strlen(w);
        float best_w_sc = -1e9;
        char best_p6[7] = "";
        
        if (L == 3) {
            // w + '_' + c1 + c2
            memcpy(p6, w, 3); p6[3] = '_';
            for (int c1 = 0; c1 < 26; c1++) {
                p6[4] = alpha[c1];
                for (int c2 = 0; c2 < 26; c2++) {
                    p6[5] = alpha[c2];
                    for (uint8_t h = 6; h <= 7; h++) {
                        pack_prefix(p6, h, data);
                        float sc = score_b0(data);
                        if (sc > best_w_sc) {
                            best_w_sc = sc;
                            memcpy(best_p6, p6, 6); best_p6[6] = '\0';
                        }
                    }
                }
            }
        } else if (L == 4) {
            // w + '_' + c1
            memcpy(p6, w, 4); p6[4] = '_';
            for (int c1 = 0; c1 < 26; c1++) {
                p6[5] = alpha[c1];
                for (uint8_t h = 6; h <= 7; h++) {
                    pack_prefix(p6, h, data);
                    float sc = score_b0(data);
                    if (sc > best_w_sc) {
                        best_w_sc = sc;
                        memcpy(best_p6, p6, 6); best_p6[6] = '\0';
                    }
                }
            }
        } else if (L == 5) {
            // w + '_'
            memcpy(p6, w, 5); p6[5] = '_';
            for (uint8_t h = 6; h <= 7; h++) {
                pack_prefix(p6, h, data);
                float sc = score_b0(data);
                if (sc > best_w_sc) {
                    best_w_sc = sc;
                    memcpy(best_p6, p6, 6); best_p6[6] = '\0';
                }
            }
        } else if (L == 6) {
            memcpy(p6, w, 6);
            for (uint8_t h = 6; h <= 7; h++) {
                pack_prefix(p6, h, data);
                float sc = score_b0(data);
                if (sc > best_w_sc) {
                    best_w_sc = sc;
                    memcpy(best_p6, p6, 6); best_p6[6] = '\0';
                }
            }
        }
        
        if (count < 100) {
            top[count].score = best_w_sc;
            strcpy(top[count].word, w);
            strcpy(top[count].p6, best_p6);
            count++;
            if (count == 100) qsort(top, 100, sizeof(Cand), comp_c);
        } else if (best_w_sc > top[99].score) {
            top[99].score = best_w_sc;
            strcpy(top[99].word, w);
            strcpy(top[99].p6, best_p6);
            qsort(top, 100, sizeof(Cand), comp_c);
        }
    }
    
    qsort(top, count, sizeof(Cand), comp_c);
    printf("\nTop 30 t-words for Block 0:\n");
    for (int i = 0; i < (count < 30 ? count : 30); i++) {
        printf("Rank %2d: Score = %6.2f | Word = %-10s | Prefix = FortID{%s...}\n",
               i + 1, top[i].score, top[i].word, top[i].p6);
    }
    return 0;
}
