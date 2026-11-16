import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128

# Let's search if any pair (m1, m2) collides across S and S+1:
print("Searching for cross-seed collisions...")
# For any fixed M, what is the probability that XXH3_128(M, S) == XXH3_128(M', S+1)?
# Let's test on 10,000 seeds for various candidate pairs!
