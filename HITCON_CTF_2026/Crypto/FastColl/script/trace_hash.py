import struct
from test_xxh3 import get_secret, mul128_fold64, avalanche, MASK64

def trace_hash(msg, seed):
    print(f"=== TRACE for len={len(msg)}, seed={hex(seed)} ===")
    secret = get_secret(seed)
    acc = [
        0xC2B2AE3D, 0x9E3779B185EBCA87, 0xC2B2AE3D27D4EB4F, 0x165667B19E3779F9,
        0x85EBCA77C2B2AE63, 0x85EBCA77, 0x27D4EB2F165667C5, 0x9E3779B1
    ]
    nbStripes = (len(msg) - 1) // 64
    for n in range(nbStripes):
        in_stripe = msg[n*64:(n+1)*64]
        sec_stripe = secret[n*8:n*8+64]
        for lane in range(8):
            data_val = struct.unpack("<Q", in_stripe[lane*8:lane*8+8])[0]
            sec_val = struct.unpack("<Q", sec_stripe[lane*8:lane*8+8])[0]
            data_key = data_val ^ sec_val
            acc[lane ^ 1] = (acc[lane ^ 1] + data_val) & MASK64
            lo32 = data_key & 0xFFFFFFFF
            hi32 = (data_key >> 32) & 0xFFFFFFFF
            acc[lane] = (acc[lane] + lo32 * hi32) & MASK64
        print(f"Stripe {n} acc:", [hex(x) for x in acc])
    
    # last stripe
    in_last = msg[len(msg)-64:]
    sec_last = secret[192 - 64 - 7 : 192 - 7]
    for lane in range(8):
        data_val = struct.unpack("<Q", in_last[lane*8:lane*8+8])[0]
        sec_val = struct.unpack("<Q", sec_last[lane*8:lane*8+8])[0]
        data_key = data_val ^ sec_val
        acc[lane ^ 1] = (acc[lane ^ 1] + data_val) & MASK64
        lo32 = data_key & 0xFFFFFFFF
        hi32 = (data_key >> 32) & 0xFFFFFFFF
        acc[lane] = (acc[lane] + lo32 * hi32) & MASK64
    print("After last stripe acc:", [hex(x) for x in acc])

    sec_low = secret[11:11+64]
    res_low = (len(msg) * 0x9E3779B185EBCA87) & MASK64
    for i in range(4):
        s0 = struct.unpack("<Q", sec_low[16*i:16*i+8])[0]
        s1 = struct.unpack("<Q", sec_low[16*i+8:16*i+16])[0]
        m = mul128_fold64(acc[2*i] ^ s0, acc[2*i+1] ^ s1)
        res_low = (res_low + m) & MASK64
        print(f"Merge low round {i}: m={hex(m)}, res={hex(res_low)}")
    low64 = avalanche(res_low)

    sec_high = secret[192 - 64 - 11 : 192 - 11]
    res_high = (~(len(msg) * 0xC2B2AE3D27D4EB4F)) & MASK64
    for i in range(4):
        s0 = struct.unpack("<Q", sec_high[16*i:16*i+8])[0]
        s1 = struct.unpack("<Q", sec_high[16*i+8:16*i+16])[0]
        m = mul128_fold64(acc[2*i] ^ s0, acc[2*i+1] ^ s1)
        res_high = (res_high + m) & MASK64
        print(f"Merge high round {i}: m={hex(m)}, res={hex(res_high)}")
    high64 = avalanche(res_high)
    print(f"Result: high64={hex(high64)}, low64={hex(low64)}")

trace_hash(b"A"*256, 0)
