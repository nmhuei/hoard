#!/usr/bin/env python3
import itertools
import re
import zlib
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(".")
IMG = ROOT / "handout" / "6981cdaa2a3e327811985683a596c916.png"
OUT = ROOT / "solve" / "attempt-codex-01" / "lsb"
OUT.mkdir(parents=True, exist_ok=True)

flag_re = re.compile(rb"FLAG-[ -~]{4,80}")
printable_re = re.compile(rb"[ -~]{8,}")


def bits_to_bytes(bits, msb_first=True):
    out = bytearray()
    n = len(bits) - (len(bits) % 8)
    for i in range(0, n, 8):
        chunk = bits[i : i + 8]
        if msb_first:
            val = 0
            for b in chunk:
                val = (val << 1) | int(b)
        else:
            val = 0
            for j, b in enumerate(chunk):
                val |= int(b) << j
        out.append(val)
    return bytes(out)


def report_blob(name, data):
    hits = []
    for rx_name, rx in [("flag", flag_re), ("printable", printable_re)]:
        for m in rx.finditer(data):
            s = m.group(0)
            if rx_name == "printable" and b"FLAG-" not in s and len(s) < 20:
                continue
            hits.append((rx_name, m.start(), s[:160]))
    if hits:
        print(f"== {name} ==")
        for kind, off, s in hits[:30]:
            print(f"{kind}@{off}: {s!r}")
    return hits


img = Image.open(IMG).convert("RGB")
arr = np.array(img)
h, w, _ = arr.shape
print(f"image {w}x{h}")

# Visual bit planes.
for bit in range(8):
    for ci, cname in enumerate("rgb"):
        plane = ((arr[:, :, ci] >> bit) & 1).astype(np.uint8) * 255
        Image.fromarray(plane, mode="L").save(OUT / f"plane_{cname}{bit}.png")
    all_plane = ((arr & (1 << bit)) > 0).any(axis=2).astype(np.uint8) * 255
    Image.fromarray(all_plane, mode="L").save(OUT / f"plane_any{bit}.png")

# Standard LSB streams.
orders = {
    "rgb": [0, 1, 2],
    "rbg": [0, 2, 1],
    "grb": [1, 0, 2],
    "gbr": [1, 2, 0],
    "brg": [2, 0, 1],
    "bgr": [2, 1, 0],
    "r": [0],
    "g": [1],
    "b": [2],
}
layouts = {
    "row": arr,
    "col": np.transpose(arr, (1, 0, 2)),
    "row_rev": arr[:, ::-1, :],
    "col_rev": np.transpose(arr[::-1, :, :], (1, 0, 2)),
}

all_hits = []
for bit_count in range(1, 5):
    for layout_name, a in layouts.items():
        for order_name, channels in orders.items():
            vals = []
            for px in a.reshape(-1, 3):
                for c in channels:
                    v = int(px[c])
                    for bit in range(bit_count):
                        vals.append((v >> bit) & 1)
            for msb in [True, False]:
                data = bits_to_bytes(vals, msb_first=msb)
                out_name = f"{layout_name}_{order_name}_{bit_count}lsb_{'msb' if msb else 'lsb'}.bin"
                (OUT / out_name).write_bytes(data)
                all_hits.extend(report_blob(out_name, data))

# Raw PNG decompressed IDAT bytes: sometimes text hides in filtered rows.
raw = IMG.read_bytes()
pos = 8
idat = bytearray()
chunks = []
while pos + 8 <= len(raw):
    ln = int.from_bytes(raw[pos : pos + 4], "big")
    typ = raw[pos + 4 : pos + 8]
    dat = raw[pos + 8 : pos + 8 + ln]
    chunks.append((typ.decode("latin1"), ln))
    if typ == b"IDAT":
        idat.extend(dat)
    pos += 12 + ln
print("chunks:", chunks)
try:
    inflated = zlib.decompress(bytes(idat))
    (OUT / "idat_inflated.bin").write_bytes(inflated)
    report_blob("idat_inflated.bin", inflated)
except Exception as e:
    print("idat decompress failed:", e)

print(f"hits={len(all_hits)} output={OUT}")
