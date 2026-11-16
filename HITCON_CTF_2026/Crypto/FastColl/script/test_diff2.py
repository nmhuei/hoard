import struct
import random

MASK32 = (1 << 32) - 1
MASK64 = (1 << 64) - 1

def f(d, s):
    lo = (d ^ s) & MASK32
    hi = (d ^ s) >> 32
    return (lo * hi) & MASK64

# Let s1 = K1 + S, s2 = K2 - S
K1 = 0xbe4ba423396cfeb8
K2 = 0x1cad21f72c81017c

# Let's test if there exist d1, d2, d1', d2' such that:
# f(d1, s1) + f(d2, s2) == f(d1', s1) + f(d2', s2) for all S
# Or for some S?
print("Testing algebraic properties...")
