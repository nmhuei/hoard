#!/usr/bin/env python3
from pathlib import Path
import base64
import itertools
import string
import zlib

blob = Path("solve/attempt-codex-01/wasm_analysis/ccvm_blob.bin").read_bytes()
d = blob[9:73]
prog = blob[73:-1]

def show(label, b):
    if b"NHNC{" in b or all((32 <= x < 127) or x in (9, 10, 13) for x in b):
        print(label, b)

print("digest_hex", d.hex())
show("raw", d)
show("rev", d[::-1])
for key in [b"auth", b"component", b"vault", b"confused", b"component-vault", b"wit-component/v2", b"CCVM1@", b"NHNC"]:
    show("xor:" + key.decode(errors="replace"), bytes(x ^ key[i % len(key)] for i, x in enumerate(d)))

for k in range(256):
    b = bytes(x ^ k for x in d)
    if b"NHNC{" in b:
        show(f"xor_byte:{k}", b)

for rot in range(8):
    b = bytes(((x >> rot) | ((x << (8 - rot)) & 0xff)) & 0xff for x in d)
    show(f"ror{rot}", b)

for label, data in [("digest", d), ("prog", prog), ("blob", blob)]:
    for w in [15, -15, 31, 47]:
        try:
            show(f"zlib:{label}:{w}", zlib.decompress(data, w))
        except Exception:
            pass

alphabet = string.ascii_letters + string.digits + "_{}-"
print("printable positions", [(i, chr(x)) for i, x in enumerate(d) if chr(x) in alphabet])
