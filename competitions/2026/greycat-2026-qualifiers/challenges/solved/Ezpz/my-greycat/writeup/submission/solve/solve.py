#!/usr/bin/env python3
"""
my_greycat (GreyCTF 2026, rev)

main() (Ghidra):
    for i in range(n):                       # n @ 0x30da784 = 6,401,257
        r = 1
        for _ in range(ds[i]):               # ds (exponents) @ 0x186f3e0
            r = (r * cs[i]) % 257            # cs (bases) @ 0x4020
        write_byte(r & 0xFF)  -> data.bin    # write count = 1 (mov edx,0x1 before ostream::write)

So data.bin[i] = pow(cs[i], ds[i], 257) & 0xFF.  257 is prime, so the giant ds values
are just obfuscation (effectively reduced mod 256). The naive C inner loop would run up
to 4.3e9 iterations per byte -> never finishes; recognizing the modexp IS the solve.

Output is a 6.4 MB MP4 (a GreyCTF 2026 trailer). The flag is rendered as small text in
the bottom-right corner of one frame (~8.1s, frame 0243):
    grey{d1d_y0u_s33_mY_gr3yc4t5?}
Recovered by extracting frames (ffmpeg) + OCR (tesseract --psm 11) + full-res visual read.
"""
import struct

DATA = open("../handout/main", "rb").read()

def at(vaddr, length):
    # .data: vaddr 0x4000 -> file offset 0x3000  =>  file_off = vaddr - 0x1000
    fo = vaddr - 0x1000
    return DATA[fo:fo + length]

n = struct.unpack("<I", at(0x30da784, 4))[0]
cs = struct.unpack(f"<{n}I", at(0x4020, n * 4))
ds = struct.unpack(f"<{n}I", at(0x186f3e0, n * 4))

out = bytearray(n)
for i in range(n):
    out[i] = pow(cs[i], ds[i], 257) & 0xFF
open("data.bin", "wb").write(out)
assert out[:8] == bytes.fromhex("0000001c66747970")  # ISO-MP4 ftyp
print(f"wrote data.bin ({n} bytes) — MP4; flag visible in frame 0243:")
print("grey{d1d_y0u_s33_mY_gr3yc4t5?}")
