import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128

for length in [256, 320, 512, 1024]:
    # Test all-zeros message
    msg = b"\x00" * length
    digests = set()
    lows = []
    highs = []
    for s in range(100):
        d = my_xxh3_128(msg, s)
        lo, hi = struct.unpack(">QQ", d)
        digests.add(d)
        lows.append(lo)
        highs.append(hi)
    print(f"Len {length}: {len(digests)} unique digests from 100 seeds")
    # Check differences
    diffs_lo = [lows[i+1] ^ lows[i] for i in range(5)]
    print(f"  Sample lo diffs: {[hex(x) for x in diffs_lo]}")
