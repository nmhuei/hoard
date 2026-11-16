/*
 * Standalone XXH3-128, exactly 256 bytes, little-endian input words.
 *
 * nvcc -O3 -std=c++17 -arch=sm_86 -Xptxas=-v,-warn-spills xxh3_eval.cu -o xxh3_eval
 * ./xxh3_eval --self-test
 * ./xxh3_eval --count 16777216 --repeat 5
 * ./xxh3_eval --mode seed --bits 32 --count 4294967296 --input message.bin \
 *     --target f1f8a93f50849ac39408a4433b952d71
 * ./xxh3_eval --mode pair-seed --input a.bin --other b.bin --count 4294967296
 * ./xxh3_eval --mode pair-param --seed 123 --input a.bin --other b.bin
 *
 * Parameter modes XOR the candidate into little-endian word XXH3_PARAM_WORD
 * of each input. Compile with -DXXH3_PARAM_WORD=7, for example, to change it.
 * --bits 32 enumerates zero-extended uint32 parameters, without wraparound;
 * --bits 64 enumerates uint64 parameters. --base is the first candidate.
 * Full 2^64 scans must be split into representable ranges.
 *
 * All modes compare BOTH 64-bit merge sums before avalanche; this is exactly
 * equivalent to full digest equality because avalanche is bijective.
 * No birthday table: target matching or specified differential pairs only.
 * The 576-byte complement construction in strategy_analysis.py is outside
 * this specialization, and its manifold density is not a 256-byte hit rate.
 *
 * Search hash arithmetic has no data-dependent control flow or local arrays.
 * Eight explicit uint64 accumulators, four compile-time stripes, no shared
 * memory, no materialized per-thread secret, no atomics, no early exits.
 * Launches are padded to full blocks; a predicate masks padding in the bitmap.
 * Lane 0 writes each warp's ballot. Padding hashes are excluded from rates.
 * ptxas, not source alone, determines register allocation: inspect its report.
 * Do not force a small -maxrregcount (it can introduce local-memory spills).
 * No 100 Mhash/s claim is made without measurement on the target GPU.
 *
 * CPU-only validation (no CUDA dependency):
 * g++ -x c++ -O3 -std=c++17 -DXXH3_CPU_ONLY xxh3_eval.cu -o xxh3_cpu
 * ./xxh3_cpu --self-test
 * ./xxh3_cpu --cpu-digest message.bin 0
 *
 * Algorithm reference: https://github.com/Cyan4973/xxHash/blob/v0.8.3/xxhash.h
 * CUDA memory model: https://docs.nvidia.com/cuda/archive/12.4.1/cuda-c-programming-guide/
 */
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#ifndef XXH3_CPU_ONLY
#include <cuda_runtime.h>
#define HD __host__ __device__ __forceinline__
#else
#define HD inline
#endif
#ifndef XXH3_PARAM_WORD
#define XXH3_PARAM_WORD 0
#endif
static_assert(XXH3_PARAM_WORD >= 0 && XXH3_PARAM_WORD < 32, "parameter word is 0..31");
using u64 = unsigned long long;
using u32 = unsigned int;
static_assert(sizeof(u64) == 8 && sizeof(u32) == 4, "integer widths");
constexpr u64 P1 = 0x9e3779b185ebca87ULL, P2 = 0xc2b2ae3d27d4eb4fULL;
constexpr u64 P3 = 0x165667b19e3779f9ULL, P4 = 0x85ebca77c2b2ae63ULL;
constexpr u64 P5 = 0x27d4eb2f165667c5ULL;
constexpr u64 SECRET[24] = {
    0xbe4ba423396cfeb8ULL, 0x1cad21f72c81017cULL, 0xdb979083e96dd4deULL, 0x1f67b3b7a4a44072ULL,
    0x78e5c0cc4ee679cbULL, 0x2172ffcc7dd05a82ULL, 0x8e2443f7744608b8ULL, 0x4c263a81e69035e0ULL,
    0xcb00c391bb52283cULL, 0xa32e531b8b65d088ULL, 0x4ef90da297486471ULL, 0xd8acdea946ef1938ULL,
    0x3f349ce33f76faa8ULL, 0x1d4f0bc7c7bbdcf9ULL, 0x3159b4cd4be0518aULL, 0x647378d9c97e9fc8ULL,
    0xc3ebd33483acc5eaULL, 0xeb6313faffa081c5ULL, 0x49daf0b751dd0d17ULL, 0x9e68d429265516d3ULL,
    0xfca1477d58be162bULL, 0xce31d07ad1b8f88fULL, 0x280416958f3acb45ULL, 0x7e404bbbcafbd7afULL
};
struct Digest { u64 low, high; };
HD bool equal(Digest a, Digest b) { return ((a.low ^ b.low) | (a.high ^ b.high)) == 0; }
HD u64 avalanche(u64 h) { h ^= h >> 37; h *= 0x165667919e3779f9ULL; return h ^ (h >> 32); }
static u64 unavalanche(u64 h) {
    h ^= h >> 32;
    h *= 0x8da8ee41d6df849ULL; // inverse of 0x165667919e3779f9 modulo 2^64
    return h ^ (h >> 37);
}
HD u64 fold(u64 a, u64 b) {
#ifdef __CUDA_ARCH__
    return (a * b) ^ __umul64hi(a, b);
#else
    const __uint128_t p = __uint128_t(a) * b;
    return u64(p) ^ u64(p >> 64);
#endif
}
HD u64 product32(u64 x) { return u64(u32(x)) * u32(x >> 32); }
template<int W> HD u64 secret_word(u64 seed) {
    constexpr u64 k = SECRET[W];
    if constexpr (W & 1) return k - seed;
    else return k + seed;
}
template<int Offset> HD u64 secret_at(u64 seed) {
    static_assert(Offset >= 0 && Offset + 8 <= 192, "secret access");
    constexpr int w = Offset / 8, shift = (Offset % 8) * 8;
    if constexpr (shift == 0) return secret_word<w>(seed);
    else return (secret_word<w>(seed) >> shift) | (secret_word<w+1>(seed) << (64-shift));
}

// The accessor gives the compiler a constant word index on every load.
struct HostMessage {
    const u64* words;
    u64 parameter;
    template<int W> HD u64 get() const {
        if constexpr (W == XXH3_PARAM_WORD) return words[W] ^ parameter;
        else return words[W];
    }
};
template<int M, int S, class Input>
HD void accumulate_pair(u64& even, u64& odd, const Input& in, u64 seed) {
    const u64 x = in.template get<M>(), y = in.template get<M+1>();
    even += y + product32(x ^ secret_at<S>(seed));
    odd  += x + product32(y ^ secret_at<S+8>(seed));
}
template<int M, int S, class Input>
HD void accumulate_512(u64& a0, u64& a1, u64& a2, u64& a3,
                       u64& a4, u64& a5, u64& a6, u64& a7,
                       const Input& in, u64 seed) {
    accumulate_pair<M,   S   >(a0, a1, in, seed);
    accumulate_pair<M+2, S+16>(a2, a3, in, seed);
    accumulate_pair<M+4, S+32>(a4, a5, in, seed);
    accumulate_pair<M+6, S+48>(a6, a7, in, seed);
}
template<int S> HD u64 merge_pair(u64 x, u64 y, u64 seed) {
    return fold(x ^ secret_at<S>(seed), y ^ secret_at<S+8>(seed));
}
template<class Input> HD Digest xxh3_256_raw(const Input& in, u64 seed) {
    u64 a0=0xc2b2ae3d, a1=P1, a2=P2, a3=P3, a4=P4, a5=0x85ebca77, a6=P5, a7=0x9e3779b1;
    accumulate_512<0,   0>(a0,a1,a2,a3,a4,a5,a6,a7,in,seed);
    accumulate_512<8,   8>(a0,a1,a2,a3,a4,a5,a6,a7,in,seed);
    accumulate_512<16, 16>(a0,a1,a2,a3,a4,a5,a6,a7,in,seed);
    accumulate_512<24,121>(a0,a1,a2,a3,a4,a5,a6,a7,in,seed);
    const u64 low = 256*P1 + merge_pair<11>(a0,a1,seed) + merge_pair<27>(a2,a3,seed)
                          + merge_pair<43>(a4,a5,seed) + merge_pair<59>(a6,a7,seed);
    const u64 high = ~(256*P2) + merge_pair<117>(a0,a1,seed) + merge_pair<133>(a2,a3,seed)
                             + merge_pair<149>(a4,a5,seed) + merge_pair<165>(a6,a7,seed);
    return {low, high};
}
HD Digest finish(Digest raw) { return {avalanche(raw.low), avalanche(raw.high)}; }

// Separate, deliberately scalar host oracle with a byte-addressed secret.
static u64 read_le(const unsigned char* p) {
    u64 x=0; for (int i=0; i<8; ++i) x |= u64(p[i]) << (8*i); return x;
}
static Digest reference(const u64* m, u64 seed) {
    unsigned char sec[192];
    for (int w=0; w<24; ++w) {
        const u64 x = (w & 1) ? SECRET[w]-seed : SECRET[w]+seed;
        for (int b=0; b<8; ++b) sec[8*w+b] = static_cast<unsigned char>(x >> (8*b));
    }
    u64 a[8] = {0xc2b2ae3d,P1,P2,P3,P4,0x85ebca77,P5,0x9e3779b1};
    for (int s=0; s<4; ++s) for (int lane=0; lane<8; ++lane) {
        u64 d=m[8*s+lane], k=d ^ read_le(sec+(s==3 ? 121 : 8*s)+8*lane);
        a[lane^1] += d; a[lane] += product32(k);
    }
    Digest r = {256*P1, ~(256*P2)};
    for (int j=0; j<4; ++j) {
        r.low += fold(a[2*j]^read_le(sec+11+16*j), a[2*j+1]^read_le(sec+19+16*j));
        r.high += fold(a[2*j]^read_le(sec+117+16*j), a[2*j+1]^read_le(sec+125+16*j));
    }
    return r;
}
static void require(bool ok, const char* message) { if (!ok) throw std::runtime_error(message); }
static u64 random64(u64& x) { x ^= x<<13; x ^= x>>7; x ^= x<<17; return x; }
static void host_tests() {
    const u64 seeds[] = {0,1,0xffffffffULL,0x100000000ULL,0x8000000000000000ULL,~0ULL};
    const Digest known[] = {
        {0x9408a4433b952d71ULL,0xf1f8a93f50849ac3ULL}, {0x524dd680208515ebULL,0x586a92837993221bULL},
        {0x9423822b6a12cbe4ULL,0xcdaff99629a6b674ULL}, {0x0aab248140f37690ULL,0x78689280cc1b62bdULL},
        {0xb2ea712a49d2eccaULL,0xb0a6a6b3bf195135ULL}, {0xb572a71ca2bae1e8ULL,0x9649787b3b15f2b7ULL}
    };
    u64 m[32]; unsigned char bytes[256];
    for (int i=0;i<256;++i) bytes[i]=static_cast<unsigned char>(i);
    for (int i=0;i<32;++i) m[i]=read_le(bytes+8*i);
    for (int i=0;i<6;++i)
        require(equal(finish(xxh3_256_raw(HostMessage{m,0},seeds[i])),known[i]),"known-answer failure");
    u64 rng=0x47c68a718dc50329ULL;
    for (int t=0;t<4096;++t) {
        for (u64& w:m) w=random64(rng);
        const u64 seed=t<6 ? seeds[t] : random64(rng), p=random64(rng);
        Digest got=xxh3_256_raw(HostMessage{m,p},seed);
        m[XXH3_PARAM_WORD]^=p;
        require(equal(got,reference(m,seed)),"scalar oracle mismatch");
        require(unavalanche(avalanche(p))==p,"avalanche inverse failure");
    }
    std::puts("CPU self-test: 6 known answers and 4096 randomized cases passed.");
}

#ifndef XXH3_CPU_ONLY
#define CUDA(call) do { cudaError_t e=(call); if(e!=cudaSuccess) \
    throw std::runtime_error(std::string(#call)+": "+cudaGetErrorString(e)); } while(0)
__constant__ u64 c_messages[2][32];
template<int Which, bool Parameter> struct BroadcastMessage {
    u64 parameter;
    template<int W> __device__ __forceinline__ u64 get() const {
        if constexpr (Parameter && W==XXH3_PARAM_WORD) return c_messages[Which][W]^parameter;
        else return c_messages[Which][W];
    }
};
struct SoAMessage {
    const u64* words;
    u64 stride, index;
    template<int W> __device__ __forceinline__ u64 get() const { return words[W*stride+index]; }
};

// Integration entry point for independent inputs. All arrays are device arrays.
// Pad stride to a block multiple; launch exactly stride threads (no tail branch).
// words[word * stride + candidate], seeds[candidate]; output arrays have stride
// elements. Both input and output transactions are coalesced within each warp.
extern "C" __global__ void xxh3_256_soa(const u64* __restrict__ words,
        const u64* __restrict__ seeds, u64 stride,
        u64* __restrict__ low, u64* __restrict__ high) {
    const u64 i=u64(blockIdx.x)*blockDim.x+threadIdx.x;
    Digest h=finish(xxh3_256_raw(SoAMessage{words,stride,i},seeds[i]));
    low[i]=h.low; high[i]=h.high;
}

// One thread per candidate. Full warps always reach ballot, even at the tail.
// There is no conditional path for hits. The only store is lane-0 predicated.
template<bool Pair, bool Parameter>
__global__ void search_kernel(u64 base, u64 count, u64 fixed_seed, Digest target, u32* hits) {
    const u64 i=u64(blockIdx.x)*blockDim.x+threadIdx.x, candidate=base+i;
    const u64 seed=Parameter ? fixed_seed : candidate;
    const Digest a=xxh3_256_raw(BroadcastMessage<0,Parameter>{candidate},seed);
    Digest b=target;
    if constexpr (Pair) b=xxh3_256_raw(BroadcastMessage<1,Parameter>{candidate},seed);
    const u32 mask=__ballot_sync(0xffffffffU, (i<count) & equal(a,b));
    if ((threadIdx.x & 31)==0) hits[i>>5]=mask;
}
struct Options {
    std::string mode="seed", input, other, target;
    u64 base=0, count=1ULL<<24, batch=1ULL<<24, seed=0;
    int bits=64, block=128, repeat=1;
};
static bool is_pair(const Options& o) { return o.mode=="pair-seed" || o.mode=="pair-param"; }
static bool is_param(const Options& o) { return o.mode=="param" || o.mode=="pair-param"; }
static void launch(const Options& o, u64 base, u64 count, Digest target, u32* hits) {
    const unsigned blocks=unsigned((count+o.block-1)/o.block);
    if (is_pair(o)) {
        if (is_param(o)) search_kernel<true,true><<<blocks,o.block>>>(base,count,o.seed,target,hits);
        else search_kernel<true,false><<<blocks,o.block>>>(base,count,o.seed,target,hits);
    } else {
        if (is_param(o)) search_kernel<false,true><<<blocks,o.block>>>(base,count,o.seed,target,hits);
        else search_kernel<false,false><<<blocks,o.block>>>(base,count,o.seed,target,hits);
    }
    CUDA(cudaGetLastError());
}
static Digest host_candidate(const u64* m, u64 p, bool parameter, u64 seed) {
    u64 copy[32]; std::copy(m,m+32,copy);
    if(parameter) copy[XXH3_PARAM_WORD]^=p;
    return reference(copy,parameter ? seed : p);
}
static void gpu_tests() {
    // Exercise device arithmetic, unaligned secret loads, all 4 modes, tails,
    // uint32 carry boundaries, uint64 endpoint, and dense/empty/sparse bitmaps.
    constexpr unsigned n=512;
    std::vector<u64> words(32*n), seeds(n), low(n), high(n);
    u64 rng=0x297a4c71ce089dabULL;
    for(unsigned i=0;i<n;++i) {
        seeds[i]=random64(rng);
        for(unsigned w=0;w<32;++w) words[w*n+i]=random64(rng);
    }
    seeds[0]=0; seeds[1]=1; seeds[2]=0xffffffffULL; seeds[3]=0x100000000ULL; seeds[4]=~0ULL;
    u64 *dw=nullptr,*ds=nullptr,*dl=nullptr,*dh=nullptr; u32* flags=nullptr;
    CUDA(cudaMalloc(&dw,words.size()*8)); CUDA(cudaMalloc(&ds,n*8));
    CUDA(cudaMalloc(&dl,n*8)); CUDA(cudaMalloc(&dh,n*8)); CUDA(cudaMalloc(&flags,64));
    CUDA(cudaMemcpy(dw,words.data(),words.size()*8,cudaMemcpyHostToDevice));
    CUDA(cudaMemcpy(ds,seeds.data(),n*8,cudaMemcpyHostToDevice));
    xxh3_256_soa<<<4,128>>>(dw,ds,n,dl,dh); CUDA(cudaGetLastError());
    CUDA(cudaMemcpy(low.data(),dl,n*8,cudaMemcpyDeviceToHost));
    CUDA(cudaMemcpy(high.data(),dh,n*8,cudaMemcpyDeviceToHost));
    for(unsigned i=0;i<n;++i) {
        u64 m[32]; for(int w=0;w<32;++w) m[w]=words[w*n+i];
        require(equal({low[i],high[i]},finish(reference(m,seeds[i]))),"GPU SoA mismatch");
    }
    u64 m[2][32]; for(auto& msg:m) for(u64& w:msg) w=random64(rng);
    for(bool identical:{false,true}) {
        if(identical) std::copy(m[0],m[0]+32,m[1]);
        CUDA(cudaMemcpyToSymbol(c_messages,m,sizeof(m)));
        for(const char* mode:{"seed","param","pair-seed","pair-param"}) {
            Options o; o.mode=mode; o.seed=~0ULL;
            for(u64 count:{1ULL,31ULL,32ULL,33ULL,127ULL,129ULL,257ULL})
                for(u64 base:{0ULL,0xfffffff0ULL,~0ULL-256}) {
                    if(count-1>~0ULL-base) continue;
                    Digest target=host_candidate(m[0],base+count/2,is_param(o),o.seed);
                    launch(o,base,count,target,flags);
                    u32 got[16]={}; CUDA(cudaMemcpy(got,flags,64,cudaMemcpyDeviceToHost));
                    const u64 padded=((count+127)/128)*128;
                    for(u64 i=0;i<padded;++i) {
                        bool expected=false;
                        if(i<count) {
                            Digest a=host_candidate(m[0],base+i,is_param(o),o.seed);
                            Digest b=is_pair(o) ? host_candidate(m[1],base+i,is_param(o),o.seed) : target;
                            expected=equal(a,b);
                        }
                        require(bool((got[i/32]>>(i%32))&1)==expected,"GPU bitmap mismatch");
                    }
                }
        }
    }
    CUDA(cudaFree(dw)); CUDA(cudaFree(ds)); CUDA(cudaFree(dl)); CUDA(cudaFree(dh)); CUDA(cudaFree(flags));
    std::puts("GPU self-test: 512 SoA hashes and all search modes/tails passed.");
}
#endif

static u64 number(const std::string& text) {
    require(!text.empty() && text[0]!='-',"expected an unsigned integer");
    size_t used=0; u64 n=std::stoull(text,&used,0);
    require(used==text.size(),"invalid integer"); return n;
}
static std::vector<u64> load_message(const std::string& file) {
    unsigned char bytes[256];
    if(file.empty()) for(int i=0;i<256;++i) bytes[i]=static_cast<unsigned char>(i);
    else {
        std::ifstream in(file,std::ios::binary);
        require(bool(in),"cannot open input file");
        in.read(reinterpret_cast<char*>(bytes),256);
        require(in.gcount()==256 && in.peek()==std::char_traits<char>::eof(),"input must be exactly 256 bytes");
    }
    std::vector<u64> m(32); for(int i=0;i<32;++i) m[i]=read_le(bytes+8*i); return m;
}
static Digest parse_digest(std::string s) {
    if(s.substr(0,2)=="0x") s=s.substr(2);
    require(s.size()==32 && s.find_first_not_of("0123456789abcdefABCDEF")==std::string::npos,
            "target must have 32 hexadecimal digits (high64 then low64)");
    Digest h={std::stoull(s.substr(16),nullptr,16),std::stoull(s.substr(0,16),nullptr,16)};
    return {unavalanche(h.low),unavalanche(h.high)};
}
static void print_digest(Digest d) { std::printf("%016llx%016llx",d.high,d.low); }
static void usage() {
    std::puts("xxh3_eval [--mode seed|param|pair-seed|pair-param] [--bits 32|64]\n"
              "  [--base N] [--count N] [--batch N] [--block 64|128|256] [--repeat N]\n"
              "  [--seed N] [--input 256-byte-file] [--other 256-byte-file]\n"
              "  [--target 32-hex-digit-digest] [--hits output.txt]\n"
              "xxh3_eval --self-test\nxxh3_eval --cpu-digest 256-byte-file seed\n"
              "Default input: bytes 0..255. Default target: digest of first candidate.\n"
              "Pair modes require distinct --input/--other. Parameters XOR one word.\n"
              "--repeat repeats each batch for timing; hits are reported once.\n"
              "--hits writes every match; console shows at most 16 per whole scan.");
}
int main(int argc,char** argv) try {
    if(argc==2 && std::string(argv[1])=="--help") { usage(); return 0; }
    if(argc==4 && std::string(argv[1])=="--cpu-digest") {
        auto m=load_message(argv[2]); print_digest(finish(xxh3_256_raw(HostMessage{m.data(),0},number(argv[3]))));
        std::puts(""); return 0;
    }
    if(argc==2 && std::string(argv[1])=="--self-test") {
        host_tests();
#ifndef XXH3_CPU_ONLY
        gpu_tests();
#endif
        return 0;
    }
#ifdef XXH3_CPU_ONLY
    usage(); return 1;
#else
    Options o; std::string hits_file;
    for(int i=1;i<argc;++i) {
        std::string key=argv[i]; require(i+1<argc,"missing option value"); std::string val=argv[++i];
        if(key=="--mode") o.mode=val; else if(key=="--input") o.input=val;
        else if(key=="--other") o.other=val; else if(key=="--target") o.target=val;
        else if(key=="--hits") hits_file=val; else if(key=="--base") o.base=number(val);
        else if(key=="--count") o.count=number(val); else if(key=="--batch") o.batch=number(val);
        else if(key=="--seed") o.seed=number(val);
        else if(key=="--bits" || key=="--block" || key=="--repeat") {
            u64 n=number(val); require(n<=unsigned(std::numeric_limits<int>::max()),"option too large");
            if(key=="--bits") o.bits=int(n); else if(key=="--block") o.block=int(n); else o.repeat=int(n);
        } else throw std::runtime_error("unknown option: "+key);
    }
    require(o.mode=="seed" || o.mode=="param" || o.mode=="pair-seed" || o.mode=="pair-param","invalid mode");
    require(o.bits==32 || o.bits==64,"bits must be 32 or 64");
    require(o.block==64 || o.block==128 || o.block==256,"block must be 64, 128 or 256");
    require(o.count && o.batch && o.batch<=(1ULL<<30) && o.repeat>0,"invalid count/batch/repeat");
    const u64 limit=o.bits==32 ? 0xffffffffULL : ~0ULL;
    require(o.base<=limit && o.count-1<=limit-o.base,"range exceeds parameter width");
    require(!is_pair(o) || (!o.input.empty() && !o.other.empty() && o.target.empty()),"pair mode needs two inputs and no target");
    require(is_pair(o) || o.other.empty(),"--other requires pair mode");
    auto a=load_message(o.input), b=is_pair(o) ? load_message(o.other) : a;
    require(!is_pair(o) || a!=b,"pair inputs are identical (every seed would match)");
    Digest target=o.target.empty() ? host_candidate(a.data(),o.base,is_param(o),o.seed) : parse_digest(o.target);
    std::ofstream hitlog;
    if(!hits_file.empty()) { hitlog.open(hits_file); require(bool(hitlog),"cannot create hits file"); }
    host_tests(); gpu_tests(); // Fail before searching if device arithmetic disagrees.
    u64 messages[2][32]; std::copy(a.begin(),a.end(),messages[0]); std::copy(b.begin(),b.end(),messages[1]);
    CUDA(cudaMemcpyToSymbol(c_messages,messages,sizeof(messages)));
    cudaDeviceProp prop{}; CUDA(cudaGetDeviceProperties(&prop,0));
    std::printf("GPU: %s, sm_%d%d; mode=%s, bits=%d, block=%d, parameter word=%d\n",
                prop.name,prop.major,prop.minor,o.mode.c_str(),o.bits,o.block,XXH3_PARAM_WORD);
    if(!is_pair(o)) { std::printf("Target: "); print_digest(finish(target));
        std::puts(o.target.empty() ? " (first candidate; benchmark sanity hit)" : ""); }
    const u64 batch=std::min(o.batch,o.count), padded=((batch+o.block-1)/o.block)*o.block;
    std::vector<u32> flags(padded/32); u32* device_flags=nullptr;
    CUDA(cudaMalloc(&device_flags,flags.size()*sizeof(u32)));
    cudaEvent_t start,stop; CUDA(cudaEventCreate(&start)); CUDA(cudaEventCreate(&stop));
    launch(o,o.base,batch,target,device_flags); CUDA(cudaDeviceSynchronize()); // warmup
    double kernel_seconds=0; u64 matches=0,shown=0;
    const auto wall_start=std::chrono::steady_clock::now();
    for(u64 done=0;done<o.count;) {
        const u64 n=std::min(batch,o.count-done), base=o.base+done;
        CUDA(cudaEventRecord(start));
        for(int r=0;r<o.repeat;++r) launch(o,base,n,target,device_flags);
        CUDA(cudaEventRecord(stop)); CUDA(cudaEventSynchronize(stop));
        float ms=0; CUDA(cudaEventElapsedTime(&ms,start,stop)); kernel_seconds+=ms*0.001;
        const size_t used=size_t((n+31)/32);
        CUDA(cudaMemcpy(flags.data(),device_flags,used*sizeof(u32),cudaMemcpyDeviceToHost));
        for(size_t w=0;w<used;++w) {
            u32 mask=flags[w];
            while(mask) {
                const unsigned bit=unsigned(__builtin_ctz(mask)); mask &= mask-1;
                const u64 candidate=base+32*w+bit;
                const Digest lhs=host_candidate(a.data(),candidate,is_param(o),o.seed);
                const Digest rhs=is_pair(o) ? host_candidate(b.data(),candidate,is_param(o),o.seed) : target;
                require(equal(lhs,rhs),"GPU hit failed CPU verification"); ++matches;
                if(shown<16) { std::printf("Match parameter=0x%016llx digest=",candidate); print_digest(finish(lhs)); std::puts(""); ++shown; }
                if(hitlog.is_open()) { char line[80]; Digest h=finish(lhs);
                    std::snprintf(line,sizeof(line),"0x%016llx %016llx%016llx\n",candidate,h.high,h.low); hitlog<<line; }
            }
        }
        done+=n;
    }
    if(hitlog.is_open()) { hitlog.flush(); require(bool(hitlog),"writing hit file failed"); }
    const double wall=std::chrono::duration<double>(std::chrono::steady_clock::now()-wall_start).count();
    const double evaluations=double(o.count)*o.repeat, hashes=evaluations*(is_pair(o)?2:1);
    std::printf("Unique candidates: %llu; matches: %llu; repetitions per batch: %d\n",o.count,matches,o.repeat);
    std::printf("CUDA events: %.6f s, %.3f Mcandidates/s, %.3f Mhashes/s\n",kernel_seconds,
                evaluations/kernel_seconds/1e6,hashes/kernel_seconds/1e6);
    std::printf("Scan wall time: %.6f s, %.3f M unique candidates/s (copies, hit verification, repeats included)\n",wall,double(o.count)/wall/1e6);
    std::printf("100 Mhash/s kernel target: %s\n",hashes/kernel_seconds>1e8 ? "PASS" : "NOT REACHED");
    CUDA(cudaEventDestroy(start)); CUDA(cudaEventDestroy(stop)); CUDA(cudaFree(device_flags));
    return 0;
#endif
} catch(const std::exception& e) { std::fprintf(stderr,"Error: %s\n",e.what()); return 1; }
