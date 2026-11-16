import z3
import struct
import time
import sys
sys.path.append("/home/light/Workspace/CTF/HITCON_CTF_2026/Crypto/FastColl/script/sterile")
import xxh3_ref as ref

B = 1 << 32
C = B - 1
MASK64 = (1 << 64) - 1

def word(buf, offset):
    return struct.unpack_from("<Q", buf, offset)[0]

INV_MUL = pow(0x165667919E3779F9, -1, 1 << 64)
def un_avalanche(y):
    h2 = y ^ (y >> 32)
    h1 = (h2 * INV_MUL) & MASK64
    return h1 ^ (h1 >> 37)

INITIAL = [
    ref.XXH_PRIME32_3, ref.XXH_PRIME64_1, ref.XXH_PRIME64_2,
    ref.XXH_PRIME64_3, ref.XXH_PRIME64_4, ref.XXH_PRIME32_2,
    ref.XXH_PRIME64_5, ref.XXH_PRIME32_1,
]

# Secret constants from kSecret
kSecret = ref.kSecret
K = [word(kSecret, 8 * i) for i in range(24)]

def solve_seed(target_rl, target_rh, known_bits=0):
    solver = z3.Solver()
    S = z3.BitVec("S", 64)

    # get_secret symbolically:
    # 12 blocks of 16 bytes:
    # block i:
    # word 2i: K[2i] + S
    # word 2i+1: K[2i+1] - S
    sec_words = []
    for i in range(12):
        sec_words.append(z3.BitVecVal(K[2*i], 64) + S)
        sec_words.append(z3.BitVecVal(K[2*i+1], 64) - S)

    # acc for msg = 0:
    acc = [z3.BitVecVal(INITIAL[i], 64) for i in range(8)]


    # stripes 0, 1, 2
    # stripe n uses sec_words starting at byte n*8.
    # Since sec_words are 8-byte aligned, stripe n uses sec_words[n : n+8]!
    for n in range(3):
        for lane in range(8):
            sec_val = sec_words[n + lane]
            lo32 = z3.Extract(31, 0, sec_val)
            hi32 = z3.Extract(63, 32, sec_val)
            prod = z3.ZeroExt(32, lo32) * z3.ZeroExt(32, hi32)
            acc[lane] = acc[lane] + prod

    # last stripe: uses secret[121:185]
    # byte 121 is 15*8 + 1 (1 byte into word 15).
    # Let us extract sec_last symbolically!
    # secret has 24 words of 8 bytes = 192 bytes.
    # secret as 192-byte bitvector:
    sec_bv = z3.Concat([sec_words[23-i] for i in range(24)]) # big-endian concat of words
    # secret[byte]: byte b is bits 8*b to 8*b+7.
    # In sec_bv (1536 bits):
    # word 0 is bits 63..0. word i is bits 64*i+63 .. 64*i.
    # 8 bytes starting at byte offset b: bits 8*b+63 .. 8*b.
    def read64(byte_offset):
        lo_bit = byte_offset * 8
        hi_bit = lo_bit + 63
        return z3.Extract(hi_bit, lo_bit, sec_bv)

    for lane in range(8):
        sec_val = read64(121 + 8 * lane)
        lo32 = z3.Extract(31, 0, sec_val)
        hi32 = z3.Extract(63, 32, sec_val)
        prod = z3.ZeroExt(32, lo32) * z3.ZeroExt(32, hi32)
        acc[lane] = acc[lane] + prod

    def mul128_fold64(lhs, rhs):
        p = z3.ZeroExt(64, lhs) * z3.ZeroExt(64, rhs)
        lo = z3.Extract(63, 0, p)
        hi = z3.Extract(127, 64, p)
        return lo ^ hi

    # merge low: sec_low = secret[11:11+64]
    res_low = z3.BitVecVal((256 * ref.XXH_PRIME64_1) & MASK64, 64)
    for p in range(4):
        s0 = read64(11 + 16 * p)
        s1 = read64(11 + 16 * p + 8)
        res_low = res_low + mul128_fold64(acc[2*p] ^ s0, acc[2*p+1] ^ s1)

    solver.add(res_low == z3.BitVecVal(target_rl, 64))

    print("Formulated Z3 model. Checking satisfiability...")
    t0 = time.time()
    if solver.check() == z3.sat:
        m = solver.model()
        s_found = m[S].as_long()
        print(f"Z3 found S = {hex(s_found)} in {time.time() - t0:.2f}s!")
        return s_found
    else:
        print(f"Z3 unsat in {time.time() - t0:.2f}s")
        return None

if __name__ == "__main__":
    S_test = 0x12345678_00000000 # test seed
    msg = b"\x00" * 256
    d = ref.xxh3_128(msg, S_test)
    hi, lo = struct.unpack(">QQ", d)
    rl = un_avalanche(lo)
    rh = un_avalanche(hi)
    print("Testing Z3 solver on S =", hex(S_test))
    solve_seed(rl, rh)
