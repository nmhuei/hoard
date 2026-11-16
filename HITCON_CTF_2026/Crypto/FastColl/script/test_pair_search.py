import struct
import random
import xxhash

# Let's test different delta patterns:
# Delta in lane 0 (bits in upper 32 bits, lower 32 bits, etc.)
m1 = bytearray(b"A" * 256)
m2 = bytearray(b"A" * 256)

# What if delta is 1 << 32 in stripe 0, and -(1 << 32) in stripe 1?
# Let's check!
delta = 1 << 32
w0 = struct.unpack("<Q", m1[0:8])[0]
w1 = struct.unpack("<Q", m1[64:72])[0]

m2[0:8] = struct.pack("<Q", (w0 + delta) & 0xFFFFFFFFFFFFFFFF)
m2[64:72] = struct.pack("<Q", (w1 - delta) & 0xFFFFFFFFFFFFFFFF)

# How often does m1 collide with m2 over random seeds?
matches = 0
N = 100000
for s in range(N):
    h1 = xxhash.xxh3_128_digest(bytes(m1), s)
    h2 = xxhash.xxh3_128_digest(bytes(m2), s)
    if h1 == h2:
        matches += 1
print(f"Tested {N} seeds, matches: {matches}")
