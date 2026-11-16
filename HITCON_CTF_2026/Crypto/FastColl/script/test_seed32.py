import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128, get_secret

def make_collision(seed):
    secret = get_secret(seed)
    s0 = struct.unpack("<Q", secret[0:8])[0]
    s1 = struct.unpack("<Q", secret[8:16])[0]
    s0_hi = s0 >> 32
    s1_hi = s1 >> 32
    
    # Message 1
    u0_1 = 1 ^ s0_hi
    u1_1 = 10 ^ s1_hi
    v0_1 = (u0_1 << 32) ^ s0
    v1_1 = (u1_1 << 32) ^ s1
    
    # Message 2
    u0_2 = 2 ^ s0_hi
    u1_2 = 9 ^ s1_hi
    v0_2 = (u0_2 << 32) ^ s0
    v1_2 = (u1_2 << 32) ^ s1
    
    m1 = bytearray(b"A" * 256)
    m2 = bytearray(b"A" * 256)
    m1[0:8] = struct.pack("<Q", v0_1)
    m1[64:72] = struct.pack("<Q", v1_1)
    m2[0:8] = struct.pack("<Q", v0_2)
    m2[64:72] = struct.pack("<Q", v1_2)
    return bytes(m1), bytes(m2)

seed1 = 0x12345678_aabbccdd
m1, m2 = make_collision(seed1)

for hi in [0x00000000, 0x11111111, 0xdeadbeef, 0xffffffff]:
    test_seed = (hi << 32) | 0xaabbccdd
    h1 = my_xxh3_128(m1, test_seed)
    h2 = my_xxh3_128(m2, test_seed)
    print(f"hi={hex(hi)}: match={h1 == h2}")
