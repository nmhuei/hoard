#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <cuda_runtime.h>
#include "block_data.h"

__constant__ uint8_t d_gf_exp[512];
__constant__ uint8_t d_gf_log[256];
__constant__ uint8_t d_gen_log[28];
__constant__ uint8_t d_B0_MASKS[344];
__constant__ uint8_t d_B0_CTS[344];
__constant__ float d_B0_FS[344];
__constant__ char d_alpha[27];

// Best results buffer on GPU
// Store top scores using atomic max / insertion
struct Result {
    float score;
    uint32_t cand_id; // packs c0..c5 and h
};

__device__ float dev_score_b0(const uint8_t *data) {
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
            uint8_t key_bit = d_bit ^ d_B0_MASKS[bit_idx] ^ d_B0_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * d_B0_FS[bit_idx];
        }
    }
    #pragma unroll
    for (int i = 0; i < 28; i++) {
        uint8_t byte_val = ecc[i];
        #pragma unroll
        for (int k = 7; k >= 0; k--, bit_idx++) {
            uint8_t d_bit = (byte_val >> k) & 1;
            uint8_t key_bit = d_bit ^ d_B0_MASKS[bit_idx] ^ d_B0_CTS[bit_idx];
            score += (2 * (int)key_bit - 1) * d_B0_FS[bit_idx];
        }
    }
    return score;
}

// Search space: c0 fixed to 't' (or search c0 in ['t', 's', 'r', 'p', 'b', 'c', 'd', 'f', 'w'])
// Let's do: c0 in 27, c1 in 27, c2 in 27, c3 in 27, c4 in 27, c5 in 27, h in 2
// Total: 774,840,978 combinations!
// We can partition by c0: 27 kernel launches, each launch tests 27^5 * 2 = 28,697,814 combinations!
__global__ void search_kernel(int c0_idx, float min_threshold, int *out_count, uint64_t *out_cands, float *out_scores, int max_out) {
    uint64_t tid = (uint64_t)blockIdx.x * blockDim.x + threadIdx.x;
    // Each thread tests 1 combination of (c1, c2, c3, c4, c5, h)
    // Total per c0: 27^5 * 2 = 28,697,814
    if (tid >= 28697814) return;
    
    uint64_t rem = tid;
    uint8_t h = (rem & 1) ? 7 : 6; rem >>= 1;
    int i5 = rem % 27; rem /= 27;
    int i4 = rem % 27; rem /= 27;
    int i3 = rem % 27; rem /= 27;
    int i2 = rem % 27; rem /= 27;
    int i1 = rem;
    
    char c0 = d_alpha[c0_idx];
    char c1 = d_alpha[i1];
    char c2 = d_alpha[i2];
    char c3 = d_alpha[i3];
    char c4 = d_alpha[i4];
    char c5 = d_alpha[i5];
    
    uint8_t data[15];
    data[0] = 0x43; data[1] = 0x44; data[2] = 0x66; data[3] = 0xf7;
    data[4] = 0x27; data[5] = 0x44; data[6] = 0x94; data[7] = 0x47;
    data[8] = 0xb0 | ((c0 >> 4) & 0x0f);
    data[9] = ((c0 & 0x0f) << 4) | ((c1 >> 4) & 0x0f);
    data[10] = ((c1 & 0x0f) << 4) | ((c2 >> 4) & 0x0f);
    data[11] = ((c2 & 0x0f) << 4) | ((c3 >> 4) & 0x0f);
    data[12] = ((c3 & 0x0f) << 4) | ((c4 >> 4) & 0x0f);
    data[13] = ((c4 & 0x0f) << 4) | ((c5 >> 4) & 0x0f);
    data[14] = ((c5 & 0x0f) << 4) | (h & 0x0f);
    
    float sc = dev_score_b0(data);
    if (sc >= min_threshold) {
        int pos = atomicAdd(out_count, 1);
        if (pos < max_out) {
            uint64_t packed = ((uint64_t)c0_idx << 30) | ((uint64_t)i1 << 25) | ((uint64_t)i2 << 20) | ((uint64_t)i3 << 15) | ((uint64_t)i4 << 10) | ((uint64_t)i5 << 5) | (h & 0x1f);
            out_cands[pos] = packed;
            out_scores[pos] = sc;
        }
    }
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
    
    const char h_alpha[] = "abcdefghijklmnopqrstuvwxyz_";
    cudaMemcpyToSymbol(d_alpha, h_alpha, 27);
    cudaMemcpyToSymbol(d_gf_exp, gf_exp, 512);
    cudaMemcpyToSymbol(d_gf_log, gf_log, 256);
    cudaMemcpyToSymbol(d_gen_log, gen_log, 28);
    cudaMemcpyToSymbol(d_B0_MASKS, B0_MASKS, 344);
    cudaMemcpyToSymbol(d_B0_CTS, B0_CTS, 344);
    cudaMemcpyToSymbol(d_B0_FS, B0_FS, 344 * sizeof(float));
    
    int max_out = 10000;
    int *d_out_count;
    uint64_t *d_out_cands;
    float *d_out_scores;
    cudaMalloc(&d_out_count, sizeof(int));
    cudaMalloc(&d_out_cands, max_out * sizeof(uint64_t));
    cudaMalloc(&d_out_scores, max_out * sizeof(float));
    cudaMemset(d_out_count, 0, sizeof(int));
    
    int threads = 256;
    int blocks = (28697814 + threads - 1) / threads;
    
    printf("Searching Block 0 on RTX 3050 GPU (sm_86)...\n");
    float min_thresh = 160.0f; // Look for score >= 175
    
    // We know c0 is 't' (index 19 in alpha: 't' - 'a' = 19)
    // Let's test c0 = 't' (index 19) first!
    int c0_idx = 19; // 't'
    printf("Testing c0 = '%c' (28,697,814 combinations)...\n", h_alpha[c0_idx]);
    
    cudaEvent_t start, stop;
    cudaEventCreate(&start);
    cudaEventCreate(&stop);
    cudaEventRecord(start);
    
    search_kernel<<<blocks, threads>>>(c0_idx, min_thresh, d_out_count, d_out_cands, d_out_scores, max_out);
    cudaDeviceSynchronize();
    
    cudaEventRecord(stop);
    cudaEventSynchronize(stop);
    float ms = 0;
    cudaEventElapsedTime(&ms, start, stop);
    
    int h_count = 0;
    cudaMemcpy(&h_count, d_out_count, sizeof(int), cudaMemcpyDeviceToHost);
    printf("Kernel finished in %.2f ms (%.1f million tests/sec)!\n", ms, (28.697814 / ms) * 1000.0);
    printf("Candidates with score >= %.1f: %d\n", min_thresh, h_count);
    
    if (h_count > 0) {
        int retrieve = (h_count < max_out ? h_count : max_out);
        uint64_t *h_cands = (uint64_t*)malloc(retrieve * sizeof(uint64_t));
        float *h_scores = (float*)malloc(retrieve * sizeof(float));
        cudaMemcpy(h_cands, d_out_cands, retrieve * sizeof(uint64_t), cudaMemcpyDeviceToHost);
        cudaMemcpy(h_scores, d_out_scores, retrieve * sizeof(float), cudaMemcpyDeviceToHost);
        

        typedef struct { float sc; uint64_t cand; } Scored;
        Scored *s_arr = (Scored*)malloc(retrieve * sizeof(Scored));
        for (int i = 0; i < retrieve; i++) { s_arr[i].sc = h_scores[i]; s_arr[i].cand = h_cands[i]; }
        for (int i = 0; i < retrieve; i++) {
            for (int j = i + 1; j < retrieve; j++) {
                if (s_arr[j].sc > s_arr[i].sc) { Scored t = s_arr[i]; s_arr[i] = s_arr[j]; s_arr[j] = t; }
            }
        }
        for (int i = 0; i < (retrieve < 30 ? retrieve : 30); i++) {
            uint64_t p = s_arr[i].cand;
            float sc = s_arr[i].sc;
            int i0 = (p >> 30) & 0x1f; int i1 = (p >> 25) & 0x1f; int i2 = (p >> 20) & 0x1f;
            int i3 = (p >> 15) & 0x1f; int i4 = (p >> 10) & 0x1f; int i5 = (p >> 5) & 0x1f; int h = p & 0x1f;
            printf("Rank %2d: Score = %6.2f | FortID{%c%c%c%c%c%c...} (c6_h=0x%x)
",
                   i + 1, sc, h_alpha[i0], h_alpha[i1], h_alpha[i2], h_alpha[i3], h_alpha[i4], h_alpha[i5], h);
        }
        if (0) {
            uint64_t p = h_cands[i];
            int i0 = (p >> 30) & 0x1f;
            int i1 = (p >> 25) & 0x1f;
            int i2 = (p >> 20) & 0x1f;
            int i3 = (p >> 15) & 0x1f;
            int i4 = (p >> 10) & 0x1f;
            int i5 = (p >> 5) & 0x1f;
            int h = p & 0x1f;
            printf("  Score: %6.2f | FortID{%c%c%c%c%c%c...} (c6_h=0x%x)\n",
                   h_scores[i], h_alpha[i0], h_alpha[i1], h_alpha[i2], h_alpha[i3], h_alpha[i4], h_alpha[i5], h);
        }
    }
    return 0;
}
