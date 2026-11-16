import struct
import xxhash

kSecret = bytes([
    0xb8, 0xfe, 0x6c, 0x39, 0x23, 0xa4, 0x4b, 0xbe, 0x7c, 0x01, 0x81, 0x2c, 0xf7, 0x21, 0xad, 0x1c,
    0xde, 0xd4, 0x6d, 0xe9, 0x83, 0x90, 0x97, 0xdb, 0x72, 0x40, 0xa4, 0xa4, 0xb7, 0xb3, 0x67, 0x1f,
    0xcb, 0x79, 0xe6, 0x4e, 0xcc, 0xc0, 0xe5, 0x78, 0x82, 0x5a, 0xd0, 0x7d, 0xcc, 0xff, 0x72, 0x21,
    0xb8, 0x08, 0x46, 0x74, 0xf7, 0x43, 0x24, 0x8e, 0xe0, 0x35, 0x90, 0xe6, 0x81, 0x3a, 0x26, 0x4c,
    0x3c, 0x28, 0x52, 0xbb, 0x91, 0xc3, 0x00, 0xcb, 0x88, 0xd0, 0x65, 0x8b, 0x1b, 0x53, 0x2e, 0xa3,
    0x71, 0x64, 0x48, 0x97, 0xa2, 0x0d, 0xf9, 0x4e, 0x38, 0x19, 0xef, 0x46, 0xa9, 0xde, 0xac, 0xd8,
    0xa8, 0xfa, 0x76, 0x3f, 0xe3, 0x9c, 0x34, 0x3f, 0xf9, 0xdc, 0xbb, 0xc7, 0xc7, 0x0b, 0x4f, 0x1d,
    0x8a, 0x51, 0xe0, 0x4b, 0xcd, 0xb4, 0x59, 0x31, 0xc8, 0x9f, 0x7e, 0xc9, 0xd9, 0x78, 0x73, 0x64,
    0xea, 0xc5, 0xac, 0x83, 0x34, 0xd3, 0xeb, 0xc3, 0xc5, 0x81, 0xa0, 0xff, 0xfa, 0x13, 0x63, 0xeb,
    0x17, 0x0d, 0xdd, 0x51, 0xb7, 0xf0, 0xda, 0x49, 0xd3, 0x16, 0x55, 0x26, 0x29, 0xd4, 0x68, 0x9e,
    0x2b, 0x16, 0xbe, 0x58, 0x7d, 0x47, 0xa1, 0xfc, 0x8f, 0xf8, 0xb8, 0xd1, 0x7a, 0xd0, 0x31, 0xce,
    0x45, 0xcb, 0x3a, 0x8f, 0x95, 0x16, 0x04, 0x28, 0xaf, 0xd7, 0xfb, 0xca, 0xbb, 0x4b, 0x40, 0x7e,
])

XXH_PRIME32_1 = 0x9E3779B1
XXH_PRIME32_2 = 0x85EBCA77
XXH_PRIME32_3 = 0xC2B2AE3D
XXH_PRIME64_1 = 0x9E3779B185EBCA87
XXH_PRIME64_2 = 0xC2B2AE3D27D4EB4F
XXH_PRIME64_3 = 0x165667B19E3779F9
XXH_PRIME64_4 = 0x85EBCA77C2B2AE63
XXH_PRIME64_5 = 0x27D4EB2F165667C5

MASK64 = 0xFFFFFFFFFFFFFFFF

def get_secret(seed):
    if seed == 0:
        return bytearray(kSecret)
    sec = bytearray(192)
    for i in range(12):
        k_lo = struct.unpack("<Q", kSecret[16*i:16*i+8])[0]
        k_hi = struct.unpack("<Q", kSecret[16*i+8:16*i+16])[0]
        s_lo = (k_lo + seed) & MASK64
        s_hi = (k_hi - seed) & MASK64
        sec[16*i:16*i+8] = struct.pack("<Q", s_lo)
        sec[16*i+8:16*i+16] = struct.pack("<Q", s_hi)
    return sec

def avalanche(h):
    h ^= (h >> 37)
    h = (h * 0x165667919E3779F9) & MASK64
    h ^= (h >> 32)
    return h

def mul128_fold64(lhs, rhs):
    prod = lhs * rhs
    lo = prod & MASK64
    hi = (prod >> 64) & MASK64
    return lo ^ hi

def mix2accs(acc0, acc1, sec0, sec1):
    return mul128_fold64(acc0 ^ sec0, acc1 ^ sec1)

def merge_accs(acc, secret_bytes, start):
    res = start & MASK64
    for i in range(4):
        sec0 = struct.unpack("<Q", secret_bytes[16*i:16*i+8])[0]
        sec1 = struct.unpack("<Q", secret_bytes[16*i+8:16*i+16])[0]
        res = (res + mix2accs(acc[2*i], acc[2*i+1], sec0, sec1)) & MASK64
    return avalanche(res)

def accumulate_512(acc, in_bytes, sec_bytes):
    for lane in range(8):
        data_val = struct.unpack("<Q", in_bytes[lane*8:lane*8+8])[0]
        sec_val = struct.unpack("<Q", sec_bytes[lane*8:lane*8+8])[0]
        data_key = data_val ^ sec_val
        acc[lane ^ 1] = (acc[lane ^ 1] + data_val) & MASK64
        # mult32to64_add64
        lo32 = data_key & 0xFFFFFFFF
        hi32 = (data_key >> 32) & 0xFFFFFFFF
        acc[lane] = (acc[lane] + lo32 * hi32) & MASK64

def my_xxh3_128(msg, seed):
    length = len(msg)
    assert 256 <= length <= 1024
    secret = get_secret(seed)
    acc = [
        XXH_PRIME32_3, XXH_PRIME64_1, XXH_PRIME64_2, XXH_PRIME64_3,
        XXH_PRIME64_4, XXH_PRIME32_2, XXH_PRIME64_5, XXH_PRIME32_1
    ]
    # nbStripes = (length - 1) // 64
    nbStripes = (length - 1) // 64
    for n in range(nbStripes):
        in_stripe = msg[n*64:(n+1)*64]
        sec_stripe = secret[n*8:n*8+64]
        accumulate_512(acc, in_stripe, sec_stripe)
    
    # last stripe
    in_last = msg[length - 64:length]
    sec_last = secret[192 - 64 - 7 : 192 - 7]
    accumulate_512(acc, in_last, sec_last)

    # finalize
    sec_low = secret[11:11+64]
    low64 = merge_accs(acc, sec_low, length * XXH_PRIME64_1)

    sec_high = secret[192 - 64 - 11 : 192 - 11]
    high64 = merge_accs(acc, sec_high, ~(length * XXH_PRIME64_2))

    return struct.pack(">QQ", high64, low64)

for seed in [0, 1, 123456789, 0xdeadbeefcafebabe]:
    msg = b"A" * 256
    mine = my_xxh3_128(msg, seed)
    expected = xxhash.xxh3_128_digest(msg, seed)
    assert mine == expected, f"Mismatch for seed {seed}: {mine.hex()} vs {expected.hex()}"
print("All matched for length 256!")

for seed in [0, 42, 999999]:
    for l in [256, 300, 512, 1000, 1024]:
        msg = bytes(range(256)) * 4
        msg = msg[:l]
        mine = my_xxh3_128(msg, seed)
        expected = xxhash.xxh3_128_digest(msg, seed)
        assert mine == expected, f"Mismatch for len {l}, seed {seed}"
print("All matched for lengths up to 1024!")
