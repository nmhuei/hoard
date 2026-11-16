import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128

# Let's check for random messages if diff in S can be matched by diff in M
print("Testing seed shift equivalence...")
msg1 = b"A" * 256
h1 = my_xxh3_128(msg1, 0)
h2 = my_xxh3_128(msg1, 1)
print("h(M, 0):", h1.hex())
print("h(M, 1):", h2.hex())
