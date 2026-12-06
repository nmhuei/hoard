from xxh3py import *
from math import gcd
import random, time

W=1<<32
M64=1<<64
MERS=(1<<64)-1
TARGET=b"Give me the flag"

def inv_xorshift_right(y, shift):
    # invert x ^ (x >> shift) on 64-bit words
    x = y & MASK
    s = shift
    while s < 64:
        x ^= x >> s
        s *= 2
    return x & MASK

def inv_avalanche(h):
    x = inv_xorshift_right(h, 32)
    x = (x * pow(PRIME_MX1, -1, 1<<64)) & MASK
    x = inv_xorshift_right(x, 37)
    return x

def popcount(x): return int(x).bit_count()

def fold_mul(A,B):
    P=A*B
    return ((P & MASK) ^ (P>>64)) & MASK

def invert_fold_mul_by_enumerating_zero_bits(A, R, max_zero_bits=22):
    """Find B with fold(A*B)==R by enumerating C=L&H bits where R has zeroes.
    Fast when R has few zero bits.
    """
    A &= MASK; R &= MASK
    if A == 0:
        return 0 if R == 0 else None
    zeros = [i for i in range(64) if ((R >> i) & 1) == 0]
    if len(zeros) > max_zero_bits:
        return None
    g = gcd(A, MERS)
    mod = MERS // g
    inv = pow((A // g) % mod, -1, mod) if mod != 1 else 0
    n = 1 << len(zeros)
    # Gray code enumeration is a bit faster than rebuilding C each time.
    C = 0
    prev_gray = 0
    for idx in range(n):
        if idx:
            gray = idx ^ (idx >> 1)
            diff = gray ^ prev_gray
            bit_index = (diff & -diff).bit_length() - 1
            C ^= 1 << zeros[bit_index]
            prev_gray = gray
        S = (R + ((C << 1) & ((1<<65)-1))) % MERS
        if S % g:
            continue
        if mod == 1:
            bases = [0]
        else:
            bases = [((S // g) * inv) % mod]
        # candidates modulo 2^64-1. Usually g == 1.
        for base in bases:
            # Avoid huge loops if g is large; for this use case g is normally tiny.
            if g <= 1024:
                for t in range(g):
                    B = base + t*mod
                    if B <= MASK and fold_mul(A,B) == R:
                        return B
            else:
                # Try the representative only; caller can retry with another R.
                B = base
                if B <= MASK and fold_mul(A,B) == R:
                    return B
                B = (base + mod) & MASK
                if fold_mul(A,B) == R:
                    return B
    return None

def final_acc_for_target(seed, length=320, max_zero_bits=20, max_trials=200000):
    sec=init_secret(seed)
    high_t=int.from_bytes(TARGET[:8],'big')
    low_t=int.from_bytes(TARGET[8:],'big')
    want_low_pre=inv_avalanche(low_t)
    want_high_pre=inv_avalanche(high_t)
    low_start=(length*P64_1)&MASK
    high_start=(~((length*P64_2)&MASK))&MASK
    Loff=11; Hoff=192-64-11
    # pair 3 zeroes both low and high
    acc=[0]*8
    # zero pair helper: acc_even = low_even, acc_odd = high_odd
    # Search over pair0 low contribution x0. Pair1 low contribution is forced.
    def g_high_for_low_direct(pair, X):
        i=pair
        le=rd64(sec,Loff+16*i); lo=rd64(sec,Loff+16*i+8)
        he=rd64(sec,Hoff+16*i); ho=rd64(sec,Hoff+16*i+8)
        ae=le ^ 1
        ao=lo ^ X
        return fold_mul(ae ^ he, ao ^ ho)
    # high-only pair 2 with low factor zero by setting acc_even=lowsec_even.
    pair_hi=2
    A = rd64(sec,Loff+16*pair_hi) ^ rd64(sec,Hoff+16*pair_hi)
    # Try deterministic pseudo-random-ish X0s (counter mixed) so we hit a low-zero residual quickly.
    for trial in range(max_trials):
        # Mix the counter to sample X0s across the word.
        x0 = avalanche((trial * 0x9E3779B97F4A7C15 + 0xD1B54A32D192ED03) & MASK)
        x1 = (want_low_pre - low_start - x0) & MASK
        gh0 = g_high_for_low_direct(0, x0)
        gh1 = g_high_for_low_direct(1, x1)
        R = (want_high_pre - high_start - gh0 - gh1) & MASK
        z = 64 - popcount(R)
        if z <= max_zero_bits:
            B = invert_fold_mul_by_enumerating_zero_bits(A, R, max_zero_bits=max_zero_bits)
            if B is not None:
                # Pair 0: low contribution x0 via factors 1*x0
                acc[0] = rd64(sec,Loff+0) ^ 1
                acc[1] = rd64(sec,Loff+8) ^ x0
                # Pair 1: low contribution x1 via factors 1*x1
                acc[2] = rd64(sec,Loff+16) ^ 1
                acc[3] = rd64(sec,Loff+24) ^ x1
                # Pair 2: low zero, high contribution R via A*B
                acc[4] = rd64(sec,Loff+32)  # low even factor zero
                acc[5] = rd64(sec,Hoff+40) ^ B
                # Pair 3: low zero and high zero
                acc[6] = rd64(sec,Loff+48)
                acc[7] = rd64(sec,Hoff+56)
                # Verify final hash from acc.
                low_pre=low_start
                high_pre=high_start
                for i in range(4):
                    low_pre=(low_pre+fold_mul(acc[2*i]^rd64(sec,Loff+16*i), acc[2*i+1]^rd64(sec,Loff+16*i+8)))&MASK
                    high_pre=(high_pre+fold_mul(acc[2*i]^rd64(sec,Hoff+16*i), acc[2*i+1]^rd64(sec,Hoff+16*i+8)))&MASK
                assert low_pre == want_low_pre and high_pre == want_high_pre, (hex(low_pre),hex(want_low_pre),hex(high_pre),hex(want_high_pre))
                return acc, {'trial':trial,'zeros':z,'x0':x0,'x1':x1,'R':R,'B':B,'A':A}
    raise RuntimeError('failed to find convenient residual')

def zero_product_lane_words(secret_words, desired_sum):
    """5 data words for one lane: every (data^secret) has low or high half zero,
    so product terms are zero, while the data words sum to desired_sum mod 2^64.
    """
    assert len(secret_words)==5
    # First two words: exact secret => key 0, product 0.
    d0=secret_words[0]
    d1=secret_words[1]
    rem=(desired_sum - d0 - d1) & MASK
    # Remaining 3 words: d2 arbitrary low/fixed high, d3 arbitrary low/fixed high,
    # d4 fixed low/arbitrary high.
    s2,s3,s4=secret_words[2],secret_words[3],secret_words[4]
    s2_hi=s2>>32; s3_hi=s3>>32; s4_lo=s4 & 0xffffffff
    rem_lo=rem & 0xffffffff
    rem_hi=rem >> 32
    low2=0
    low3=(rem_lo - s4_lo) & 0xffffffff
    carry=(low2 + low3 + s4_lo) >> 32
    high4=(rem_hi - s2_hi - s3_hi - carry) & 0xffffffff
    d2=(s2_hi<<32) | low2              # key high half zero
    d3=(s3_hi<<32) | low3             # key high half zero
    d4=(high4<<32) | s4_lo            # key low half zero
    words=[d0,d1,d2,d3,d4]
    assert sum(words) & MASK == desired_sum & MASK
    for d,s in zip(words,secret_words):
        k=d^s
        assert ((k & 0xffffffff)==0) or ((k>>32)==0)
        assert ((k & 0xffffffff)*(k>>32)) & MASK == 0
    return words

def payload_for_acc(seed, acc, length=320):
    assert length==320
    sec=init_secret(seed)
    # five stripes for len=320: offsets 0,64,128,192,256; secret offsets 0,8,16,24,121
    secret_offsets=[0,8,16,24,192-64-7]
    data_words=[[0]*5 for _ in range(8)]
    init=[P32_3,P64_1,P64_2,P64_3,P64_4,P32_2,P64_5,P32_1]
    for lane in range(8):
        # lane's data values are added into acc[lane^1]; product sum for this lane is zero.
        desired_sum=(acc[lane^1]-init[lane^1])&MASK
        sw=[rd64(sec, off+8*lane) for off in secret_offsets]
        data_words[lane]=zero_product_lane_words(sw, desired_sum)
    # Interleave lane words into 5 stripes.
    out=bytearray(length)
    for stripe in range(5):
        for lane in range(8):
            out[stripe*64+lane*8:stripe*64+lane*8+8]=data_words[lane][stripe].to_bytes(8,'little')
    # Verify accumulator exactly.
    test_acc=[P32_3,P64_1,P64_2,P64_3,P64_4,P32_2,P64_5,P32_1]
    for stripe,soff in enumerate(secret_offsets):
        accumulate_512(test_acc,out,stripe*64,sec,soff)
    assert test_acc == [x&MASK for x in acc], ([hex(x) for x in test_acc],[hex(x) for x in acc])
    return bytes(out)

def forge_for_seed(seed):
    acc,info=final_acc_for_target(seed)
    payload=payload_for_acc(seed,acc)
    assert len(payload)>256
    assert digest(payload,seed)==TARGET, (digest(payload,seed).hex(), TARGET.hex())
    return payload,info

if __name__=='__main__':
    for seed in [0,1,0x123456789abcdef0,random.getrandbits(64),random.getrandbits(64)]:
        t=time.time(); payload,info=forge_for_seed(seed); dt=time.time()-t
        print('seed',hex(seed),'len',len(payload),'time',dt,'info',info)
        print(digest(payload,seed), digest(payload,seed)==TARGET)
