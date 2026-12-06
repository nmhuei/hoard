#!/usr/bin/env python3
"""Final extraction step for GreyCTF Training Shooting Flags.

The ECP5 CRAM/netlist simulation recovers these 32 displayed bytes from the
flag branch.  The old GreyArmy shooting_flags transform displays
rol(flag[i], i % 8), so reverse it with ror(..., i % 8).
"""

def ror(x: int, r: int) -> int:
    r &= 7
    return ((x >> r) | (x << (8 - r))) & 0xff

# Bytes driven by the flag branch, in display order, from the G_HPBX0100 domain.
displayed = bytes.fromhex(
    "67 e4 95 cb b7 8d 5b b0 6f be a5 6b 16 ec 5a 37 "
    "65 be c9 2b 67 ce 5a 37 7d f2 e5 cb 97 2f 5e bc"
)

recovered = bytes(ror(b, i % 8) for i, b in enumerate(displayed))
print("displayed:", displayed.hex(" "))
print("unrotated:", recovered.decode("ascii"))
print("flag:", recovered.split(b"}", 1)[0].decode("ascii") + "}")
