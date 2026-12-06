#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#include <cuda_runtime.h>
#include "block_data.h"
#include "markov_data.h"

__constant__ uint8_t d_gf_exp[512];
__constant__ uint8_t d_gf_log[256];
__constant__ uint8_t d_gen_log[28];
__constant__ uint8_t d_B0_MASKS[344];
__constant__ uint8_t d_B0_CTS[344];
__constant__ float d_B0_FS[344];
__constant__ char d_alpha[27];
__constant__ float d_table[43*256],d_pairweight;
__constant__ int d_pa[28],d_pb[28],d_off[344];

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
    
    uint8_t vals[43];
    for(int i=0;i<15;i++)vals[i]=data[i];
    for(int i=0;i<28;i++)vals[i+15]=ecc[i];
    float score=0;
    for(int i=0;i<43;i++)score+=d_table[i*256+vals[i]];
    for(int i=0;i<28;i++) {
      int a=d_pa[i], b=d_pb[i];
      int ka=((vals[a/8]>>(7-a%8))&1)^d_off[a];
      int kb=((vals[b/8]>>(7-b%8))&1)^d_off[b];
      score+= d_pairweight*(ka!=kb);
    }

    return score;
}

__global__ void search_kernel(int c0_idx, float min_threshold, int *out_count, uint64_t *out_cands, float *out_scores, int max_out) {
    uint64_t tid = (uint64_t)blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= 43046721) return;
    
    uint64_t rem = tid;
    uint8_t h = 5 + rem % 3; rem /= 3;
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

typedef struct {
    float sc;
    uint64_t cand;
} Scored;

int comp_s(const void *a, const void *b) {
    float sa = ((const Scored*)a)->sc;
    float sb = ((const Scored*)b)->sc;
    if (sb > sa) return 1;
    if (sb < sa) return -1;
    return 0;
}

int main(int argc, char **argv) {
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
    
    float table[43*256]={0};
    float scale=argc>1?atof(argv[1]):0.5;
    float weight=argc>2?atof(argv[2]):0.85;
    for(int i=0;i<43;i++)for(int val=0;val<256;val++) {
      for(int k=0;k<8;k++) {
        int key=((val>>(7-k))&1)^H_OFF[8*i+k];
        table[i*256+val]+=scale*(2*key-1)*B0_FS[8*i+k];
      }
      for(int j=0;j<228;j++) {
        int a=H_PA[j],b=H_PB[j];
        if(a/8!=i)continue;
        int ka=((val>>(7-a%8))&1)^H_OFF[a];
        if(b>=344)table[i*256+val]+=weight*(ka!=b-344);
        else if(b/8==i) {
          int kb=((val>>(7-b%8))&1)^H_OFF[b];
          table[i*256+val]+=weight*(ka!=kb);
        }
      }
    }
    int pa[28],pb[28],nn=0;
    for(int j=0;j<228;j++)if(H_PB[j]<344 && H_PA[j]/8!=H_PB[j]/8) {
      pa[nn]=H_PA[j];pb[nn++]=H_PB[j];
    }
    cudaMemcpyToSymbol(d_table,table,sizeof(table));
    cudaMemcpyToSymbol(d_pa,pa,sizeof(pa));cudaMemcpyToSymbol(d_pb,pb,sizeof(pb));
    cudaMemcpyToSymbol(d_off,H_OFF,sizeof(H_OFF));cudaMemcpyToSymbol(d_pairweight,&weight,sizeof(weight));
    int max_out = 50000;
    int *d_out_count;
    uint64_t *d_out_cands;
    float *d_out_scores;
    cudaMalloc(&d_out_count, sizeof(int));
    cudaMalloc(&d_out_cands, max_out * sizeof(uint64_t));
    cudaMalloc(&d_out_scores, max_out * sizeof(float));
    
    int threads = 256;
    int blocks = (43046721 + threads - 1) / threads;
    
    float min_thresh = argc>3?atof(argv[3]):215.0f; // Only keep highest scores >= 168
    printf("Starting GLOBAL search over ALL 774,840,978 combinations of (c0..c5, c6_h)...\n");
    
    cudaEvent_t start, stop;
    cudaEventCreate(&start);
    cudaEventCreate(&stop);
    cudaEventRecord(start);
    
    cudaMemset(d_out_count, 0, sizeof(int));
    
    for (int c0_idx = 0; c0_idx < 27; c0_idx++) {
        search_kernel<<<blocks, threads>>>(c0_idx, min_thresh, d_out_count, d_out_cands, d_out_scores, max_out);
    }
    cudaDeviceSynchronize();
    
    cudaEventRecord(stop);
    cudaEventSynchronize(stop);
    float ms = 0;
    cudaEventElapsedTime(&ms, start, stop);
    
    int total_found = 0;
    cudaMemcpy(&total_found, d_out_count, sizeof(int), cudaMemcpyDeviceToHost);
    printf("Global search over 774.8M candidates completed in %.2f seconds (%.1f million tests/sec)!\n",
           ms / 1000.0f, (774.840978 / (ms / 1000.0f)));
    printf("Candidates found with score >= %.1f: %d\n", min_thresh, total_found);
    
    if (total_found > 0) {
        int retrieve = (total_found < max_out ? total_found : max_out);
        uint64_t *h_cands = (uint64_t*)malloc(retrieve * sizeof(uint64_t));
        float *h_scores = (float*)malloc(retrieve * sizeof(float));
        cudaMemcpy(h_cands, d_out_cands, retrieve * sizeof(uint64_t), cudaMemcpyDeviceToHost);
        cudaMemcpy(h_scores, d_out_scores, retrieve * sizeof(float), cudaMemcpyDeviceToHost);
        
        Scored *s_arr = (Scored*)malloc(retrieve * sizeof(Scored));
        for (int i = 0; i < retrieve; i++) {
            s_arr[i].sc = h_scores[i];
            s_arr[i].cand = h_cands[i];
        }
        qsort(s_arr, retrieve, sizeof(Scored), comp_s);
        
        printf("\nTop 30 GLOBAL winners for Block 0:\n");
        for (int i = 0; i < (retrieve < 30 ? retrieve : 30); i++) {
            uint64_t p = s_arr[i].cand;
            float sc = s_arr[i].sc;
            int i0 = (p >> 30) & 0x1f;
            int i1 = (p >> 25) & 0x1f;
            int i2 = (p >> 20) & 0x1f;
            int i3 = (p >> 15) & 0x1f;
            int i4 = (p >> 10) & 0x1f;
            int i5 = (p >> 5) & 0x1f;
            int h = p & 0x1f;
            printf("Rank %2d: Score = %6.2f | FortID{%c%c%c%c%c%c...} (c6_h=0x%x)\n",
                   i + 1, sc, h_alpha[i0], h_alpha[i1], h_alpha[i2], h_alpha[i3], h_alpha[i4], h_alpha[i5], h);
        }
    }
    return 0;
}
