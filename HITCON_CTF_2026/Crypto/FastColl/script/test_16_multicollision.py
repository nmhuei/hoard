import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128, kSecret, MASK64
MASK32 = 0xFFFFFFFF

# kSecret[7]
K7 = struct.unpack("<Q", kSecret[7*8:8*8])[0]
print("K7:", hex(K7))

D = 0x000000007fffffff
D_prime = (~D) & MASK64

# Condition: (lo32(K7 - S) ^ 0x7fffffff) + hi32(K7 - S) == 0xfffffffe (mod 2^32)
# Let us find a seed S satisfying this condition:
# Pick any lo32_val in [0..2^32-1]:
lo32_val = 0x12345678
hi32_val = (0xfffffffe - (lo32_val ^ 0x7fffffff)) & 0xFFFFFFFF

# We want K7 - S == (hi32_val << 32) | lo32_val
target_K7_minus_S = (hi32_val << 32) | lo32_val
S = (K7 - target_K7_minus_S) & MASK64

# Verify condition on K7 - S:
w7 = (K7 - S) & MASK64
lo = w7 & 0xFFFFFFFF
hi = (w7 >> 32) & 0xFFFFFFFF
assert ((lo ^ 0x7fffffff) + hi) & 0xFFFFFFFF == 0xfffffffe
print(f"Found weak seed S = {hex(S)}!")

# Build the 16 messages of length 576 bytes:
# Length 576 bytes = 9 stripes (8 regular stripes 0..7 + 1 last stripe at bytes 512..576)
messages = []
for bits in range(16):
    msg = bytearray(576)
    
    # 4 pairs:
    # Pair 0: Lane 0 in Stripe 7, Lane 1 in Stripe 6
    val0 = D_prime if (bits & 1) else D
    msg[(7 * 64) + (0 * 8) : (7 * 64) + (0 * 8) + 8] = struct.pack("<Q", val0)
    msg[(6 * 64) + (1 * 8) : (6 * 64) + (1 * 8) + 8] = struct.pack("<Q", val0)
    
    # Pair 1: Lane 2 in Stripe 5, Lane 3 in Stripe 4
    val1 = D_prime if (bits & 2) else D
    msg[(5 * 64) + (2 * 8) : (5 * 64) + (2 * 8) + 8] = struct.pack("<Q", val1)
    msg[(4 * 64) + (3 * 8) : (4 * 64) + (3 * 8) + 8] = struct.pack("<Q", val1)
    
    # Pair 2: Lane 4 in Stripe 3, Lane 5 in Stripe 2
    val2 = D_prime if (bits & 4) else D
    msg[(3 * 64) + (4 * 8) : (3 * 64) + (4 * 8) + 8] = struct.pack("<Q", val2)
    msg[(2 * 64) + (5 * 8) : (2 * 64) + (5 * 8) + 8] = struct.pack("<Q", val2)
    
    # Pair 3: Lane 6 in Stripe 1, Lane 7 in Stripe 0
    val3 = D_prime if (bits & 8) else D
    msg[(1 * 64) + (6 * 8) : (1 * 64) + (6 * 8) + 8] = struct.pack("<Q", val3)
    msg[(0 * 64) + (7 * 8) : (0 * 64) + (7 * 8) + 8] = struct.pack("<Q", val3)
    
    messages.append(bytes(msg))

# Now test all 16 messages with seed S!
hashes = [my_xxh3_128(m, S) for m in messages]
print(f"Hash of msg 0: {hashes[0].hex()}")
print(f"Hash of msg 1: {hashes[1].hex()}")
all_equal = all(h == hashes[0] for h in hashes)
print(f"All 16 messages collide simultaneously? {all_equal}")
