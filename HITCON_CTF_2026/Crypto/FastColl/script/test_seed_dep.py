import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128

msg = b"A" * 256
for seed in range(5):
    d = my_xxh3_128(msg, seed)
    lo, hi = struct.unpack(">QQ", d)
    print(f"seed={seed}: lo={hex(lo)}, hi={hex(hi)}")
