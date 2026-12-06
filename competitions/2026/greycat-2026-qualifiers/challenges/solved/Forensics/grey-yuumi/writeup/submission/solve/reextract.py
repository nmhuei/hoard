#!/usr/bin/env python3
"""Re-extract ALL frames fresh from the ROFL (don't trust saved fXX.bin which are in
inconsistent obfuscation states). For each decompressed frame report frac0x00/frac0x1d
both raw and after ^0x1d, plus first bytes. Establish the true de-obfuscation per frame.
Save clean plaintext frames to solve/plain/pXX.bin (frame ^0x1d if obfuscated, else as-is)."""
import struct, os, re
import numpy as np, zstandard as zstd

HERE = os.path.dirname(__file__)
ROFL = os.path.join(HERE, "extract", "grey_yuumi.rofl")
data = open(ROFL, "rb").read()
ZMAGIC = bytes.fromhex("28b52ffd")
offs = [m.start() for m in re.finditer(re.escape(ZMAGIC), data)]
dctx = zstd.ZstdDecompressor()
def decomp(o):
    dec, comp = struct.unpack_from("<II", data, o-8)
    raw = data[o:o+comp]
    try: return dctx.decompress(raw, max_output_size=dec+64)
    except Exception:
        return dctx.stream_reader(raw, read_across_frames=False).read()

OUT = os.path.join(HERE, "plain"); os.makedirs(OUT, exist_ok=True)
log = open(os.path.join(HERE, "reextract_out.txt"), "w")
def P(*a): print(*a, file=log)

P(f"zstd frames found: {len(offs)}")
P("idx   len     raw00  raw1d   xor00  xor1d   first16(raw)             first16(^1d)")
for i,o in enumerate(offs):
    buf = np.frombuffer(decomp(o), dtype=np.uint8)
    x = buf ^ 0x1d
    r00=(buf==0).mean(); r1d=(buf==0x1d).mean(); x00=(x==0).mean(); x1d=(x==0x1d).mean()
    # decide plaintext: the version that is more zero-heavy / less 1d-heavy
    plain = buf if r1d < x1d else x
    plain.tofile(os.path.join(OUT, f"p{i:02d}.bin"))
    P(f"{i:3} {len(buf):8} {r00:6.3f} {r1d:6.3f}  {x00:6.3f} {x1d:6.3f}  "
      f"{buf[:16].tobytes().hex():32} {x[:16].tobytes().hex()}")
log.close()
print("done; wrote plain/p00..pNN.bin")
