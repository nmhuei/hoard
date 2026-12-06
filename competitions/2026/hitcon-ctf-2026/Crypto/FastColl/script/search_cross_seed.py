import struct
import sys
import random
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128, get_secret, kSecret

# Let us analyze what happens when seed is S vs S + 1
# Can we find any pair of messages (m1, m2) where my_xxh3_128(m1, S) == my_xxh3_128(m2, S + 1)?

# Let us test 100,000 seeds S
# If we store hash(m1, S) in a hash table, can we see if hash(m2, S + 1) matches for ANY seed?
print("Testing search across seeds...")
