#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <cuda_runtime.h>
#include "block_data.h"

// Constant memory for generator polynomial, tables, and block data
__constant__ uint8_t d_GEN[28];
__constant__ uint8_t d_gf_exp[512];
__constant__ uint8_t d_gf_log[256];
__constant__ uint8_t d_gen_log[28];
__constant__ uint8_t d_B3_MASKS[344];
__constant__ uint8_t d_B3_CTS[344];
__constant__ float d_B3_FS[344];

// Device function to encode 15 bytes to 43 bytes and score against B3
__device__ float dev_score_b3(const uint8_t *data) {
    uint8_t ecc[28] = {0};
    #pragma unroll
    for (int i = 0; i < 15; i++) {
        uint8_t m = data[i] ^ ecc[0];
        #pragma unroll
        for (int j = 0; j < 27; j++) ecc[j] = ecc[j + 1];
        ecc[27] = 0;
        if (m != 0) {
            int log_m = d_gf_log[m];
            #pragma unroll
            for (int j = 0; j < 28; j++) {
                ecc[j] ^= d_gf_exp[log_m + d_gen_log[j]];
            }
        }
    }
    
    float score = 0.0f;
    int bit_idx = 0;
    #pragma unroll
    for (int i = 0; i < 15; i++) {
        uint8_t byte_val = data[i];
        #pragma unroll
        for (int k = 7; k >= 0; k--, bit_idx++) {
            uint8_t d_bit = (byte_val >> k) & 1;
            uint8_t key_bit = d_bit ^ d_B3_MASKS[bit_idx] ^ d_B3_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * d_B3_FS[bit_idx];
        }
    }
    #pragma unroll
    for (int i = 0; i < 28; i++) {
        uint8_t byte_val = ecc[i];
        #pragma unroll
        for (int k = 7; k >= 0; k--, bit_idx++) {
            uint8_t d_bit = (byte_val >> k) & 1;
            uint8_t key_bit = d_bit ^ d_B3_MASKS[bit_idx] ^ B3_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * d_B3_FS[bit_idx];
        }
    }
    return score;
}

// Struct for candidate endings: 8 bytes (c36..c43)
typedef struct {
    char s[8];
} CandStr;

__global__ void score_kernel(const CandStr *cands, int num_cands, float *out_scores) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx >= num_cands) return;
    
    const char *s = cands[idx].s;
    uint8_t data[15];
    data[0] = ((s[0] & 0x0f) << 4) | ((s[1] >> 4) & 0x0f);
    data[1] = ((s[1] & 0x0f) << 4) | ((s[2] >> 4) & 0x0f);
    data[2] = ((s[2] & 0x0f) << 4) | ((s[3] >> 4) & 0x0f);
    data[3] = ((s[3] & 0x0f) << 4) | ((s[4] >> 4) & 0x0f);
    data[4] = ((s[4] & 0x0f) << 4) | ((s[5] >> 4) & 0x0f);
    data[5] = ((s[5] & 0x0f) << 4) | ((s[6] >> 4) & 0x0f);
    data[6] = ((s[6] & 0x0f) << 4) | ((s[7] >> 4) & 0x0f);
    data[7] = ((s[7] & 0x0f) << 4) | 0x07;
    data[8] = 0xd0;
    data[9] = 0xec; data[10] = 0x11; data[11] = 0xec;
    data[12] = 0x11; data[13] = 0xec; data[14] = 0x11;
    
    out_scores[idx] = dev_score_b3(data);
}

int main() {
    uint8_t GEN[28] = {
        252, 9, 28, 13, 18, 251, 208, 150, 103, 174, 100, 41, 167, 12,
        247, 56, 117, 119, 233, 127, 181, 100, 121, 147, 176, 74, 58, 197
    };
    uint8_t gf_exp[512], gf_log[256], gen_log[28];
    int x = 1;
    for (int i = 0; i < 255; i++) {
        gf_exp[i] = x; gf_log[x] = i;
        x <<= 1;
        if (x & 0x100) x ^= 0x11d;
    }
    for (int i = 255; i < 512; i++) gf_exp[i] = gf_exp[i - 255];
    gf_log[0] = 0;
    for (int i = 0; i < 28; i++) gen_log[i] = gf_log[GEN[i]];
    
    cudaMemcpyToSymbol(d_GEN, GEN, 28);
    cudaMemcpyToSymbol(d_gf_exp, gf_exp, 512);
    cudaMemcpyToSymbol(d_gf_log, gf_log, 256);
    cudaMemcpyToSymbol(d_gen_log, gen_log, 28);
    cudaMemcpyToSymbol(d_B3_MASKS, B3_MASKS, 344);
    cudaMemcpyToSymbol(d_B3_CTS, B3_CTS, 344);
    cudaMemcpyToSymbol(d_B3_FS, B3_FS, 344 * sizeof(float));
    
    printf("GPU memory initialized!\n");
    return 0;
}
