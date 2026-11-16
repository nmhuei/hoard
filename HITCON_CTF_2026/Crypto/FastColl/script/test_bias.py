import struct
import sys
sys.path.append("HITCON_CTF_2026/Crypto/FastColl/script")
from test_xxh3 import my_xxh3_128

for pattern in [b"\x00", b"\xff", b"\xaa", b"\x55", b"A"]:
    msg = pattern * 256
    and_mask_lo = 0xFFFFFFFFFFFFFFFF
    or_mask_lo = 0
    and_mask_hi = 0xFFFFFFFFFFFFFFFF
    or_mask_hi = 0
    for s in range(1000):
        d = my_xxh3_128(msg, s)
        hi, lo = struct.unpack(">QQ", d)
        and_mask_lo &= lo
        or_mask_lo |= lo
        and_mask_hi &= hi
        or_mask_hi |= hi
    print(f"Pattern {pattern}:")
    print(f"  lo: always 0 bits: {bin(~or_mask_lo & 0xFFFFFFFFFFFFFFFF).count('1')}, always 1 bits: {bin(and_mask_lo).count('1')}")
    print(f"  hi: always 0 bits: {bin(~or_mask_hi & 0xFFFFFFFFFFFFFFFF).count('1')}, always 1 bits: {bin(and_mask_hi).count('1')}")
