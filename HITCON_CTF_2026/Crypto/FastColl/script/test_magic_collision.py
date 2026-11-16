import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128, get_secret, MASK64

# Let's set up the pair (m1, m2):
# We need:
# Lane 0 in Stripe 0: v0
# Lane 0 in Stripe 1: v1
# In m2:
# Lane 0 in Stripe 0: v0 + (1 << 32)
# Lane 0 in Stripe 1: v1 - (1 << 32)
#
# Lower 32 bits:
# We need (v0 & 0xFFFFFFFF) ^ (v1 & 0xFFFFFFFF) == 0x15edffb4
# For example:
# v0_lo = 0x15edffb4
# v1_lo = 0x00000000
#
# Upper 32 bits of v0 and v1:
# For Delta P0 to be +lo:
# (v0 >> 32) ^ s0_hi must have the bit flipped by +1 without carry.
# Specifically, we want ((v0 >> 32) ^ s0_hi) to change by +1 when (v0 >> 32) changes by +1.
# This happens when s0_hi has 0 in the lowest bit (probability 1/2)!
# And ((v1 >> 32) ^ s1_hi) changes by -1 when (v1 >> 32) changes by -1.
# This happens when s1_hi has 0 in the lowest bit (probability 1/2)!
# So let v0_hi = 0, v1_hi = 1.

v0 = 0x15edffb4
v1 = (1 << 32)

v0_prime = v0 + (1 << 32)
v1_prime = v1 - (1 << 32)

m1 = bytearray(b"A" * 256)
m2 = bytearray(b"A" * 256)

m1[0:8] = struct.pack("<Q", v0)
m1[64:72] = struct.pack("<Q", v1)

m2[0:8] = struct.pack("<Q", v0_prime)
m2[64:72] = struct.pack("<Q", v1_prime)

print("m1 != m2:", m1 != m2)

# Now let's test how many seeds collide!
N = 100000
matches = 0
for s in range(N):
    h1 = my_xxh3_128(bytes(m1), s)
    h2 = my_xxh3_128(bytes(m2), s)
    if h1 == h2:
        matches += 1
        if matches <= 5:
            print(f"Collision at seed {s}: {h1.hex()}")

print(f"Tested {N} seeds: found {matches} collisions! ({matches/N*100:.3f}%)")
