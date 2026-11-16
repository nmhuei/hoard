"""Demonstration of verified algebraic properties in XXH3-128.
"""

from __future__ import annotations
import struct
from xxh3_ref import xxh3_128, get_secret, kSecret, MASK64, MASK32

def demo_upper_32_bit_invariance():
    """Shows that lower-32-bit aligned messages produce identical outputs
    regardless of the upper 32 bits of the seed.
    """
    seed_base = 0x00000000_aabbccdd
    secret = get_secret(seed_base)
    s0 = struct.unpack("<Q", secret[0:8])[0]
    s1 = struct.unpack("<Q", secret[8:16])[0]
    s0_hi = s0 >> 32
    s1_hi = s1 >> 32

    # Buffer 1
    u0_1 = 1 ^ s0_hi
    u1_1 = 10 ^ s1_hi
    v0_1 = (u0_1 << 32) ^ s0
    v1_1 = (u1_1 << 32) ^ s1

    # Buffer 2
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

    # Test across random upper 32 bits
    for hi in [0x00000000, 0x12345678, 0xdeadbeef, 0xffffffff]:
        test_seed = (hi << 32) | 0xaabbccdd
        h1 = xxh3_128(bytes(m1), test_seed)
        h2 = xxh3_128(bytes(m2), test_seed)
        assert h1 == h2, f"Failed for hi={hex(hi)}"
    print("[+] Upper 32-bit invariance verified across all tested upper words!")

def demo_single_seed_multicollision():
    """Shows that a 576-byte message can generate 16 identical digests
    for seeds satisfying ((lo ^ 0x7fffffff) + hi) & 0xffffffff == 0xfffffffe.
    """
    K7 = struct.unpack("<Q", kSecret[7*8:8*8])[0]
    D = 0x000000007fffffff
    D_prime = (~D) & MASK64

    lo32_val = 0x12345678
    hi32_val = (0xfffffffe - (lo32_val ^ 0x7fffffff)) & MASK32
    target = (hi32_val << 32) | lo32_val
    S = (K7 - target) & MASK64

    messages = []
    for bits in range(16):
        msg = bytearray(576)
        val0 = D_prime if (bits & 1) else D
        msg[(7 * 64) + (0 * 8) : (7 * 64) + (0 * 8) + 8] = struct.pack("<Q", val0)
        msg[(6 * 64) + (1 * 8) : (6 * 64) + (1 * 8) + 8] = struct.pack("<Q", val0)
        
        val1 = D_prime if (bits & 2) else D
        msg[(5 * 64) + (2 * 8) : (5 * 64) + (2 * 8) + 8] = struct.pack("<Q", val1)
        msg[(4 * 64) + (3 * 8) : (4 * 64) + (3 * 8) + 8] = struct.pack("<Q", val1)
        
        val2 = D_prime if (bits & 4) else D
        msg[(3 * 64) + (4 * 8) : (3 * 64) + (4 * 8) + 8] = struct.pack("<Q", val2)
        msg[(2 * 64) + (5 * 8) : (2 * 64) + (5 * 8) + 8] = struct.pack("<Q", val2)
        
        val3 = D_prime if (bits & 8) else D
        msg[(1 * 64) + (6 * 8) : (1 * 64) + (6 * 8) + 8] = struct.pack("<Q", val3)
        msg[(0 * 64) + (7 * 8) : (0 * 64) + (7 * 8) + 8] = struct.pack("<Q", val3)
        messages.append(bytes(msg))

    digests = [xxh3_128(m, S) for m in messages]
    assert all(d == digests[0] for d in digests)
    print(f"[+] 16-way multicollision verified for seed {hex(S)}!")

if __name__ == "__main__":
    demo_upper_32_bit_invariance()
    demo_single_seed_multicollision()
