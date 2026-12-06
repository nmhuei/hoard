#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import os
import re
import struct
import sys
from pathlib import Path

try:
    from PIL import Image, ImageSequence
except Exception as exc:
    print(f"[!] PIL unavailable: {exc}")
    Image = None
    ImageSequence = None


GIF = Path("solve/attempt-codex-01/work/extract/5411333e505440020a1799da6071851b.gif")
OUT = Path("solve/attempt-codex-01/work/gif_triage")
OUT.mkdir(parents=True, exist_ok=True)

data = GIF.read_bytes()
print(f"file={GIF}")
print(f"size={len(data)} sha256={hashlib.sha256(data).hexdigest()}")
print(f"header={data[:13]!r}")

print("\n[*] printable strings len>=4")
for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
    s = m.group().decode("latin1")
    if len(s) >= 4:
        print(f"{m.start():08x}: {s[:160]}")

print("\n[*] GIF block scan")
pos = 13
packed = data[10]
if packed & 0x80:
    gct_len = 3 * (2 ** ((packed & 0x07) + 1))
    print(f"global_color_table offset=0x{pos:x} length={gct_len}")
    pos += gct_len
frames = 0
comments = []
apps = []
while pos < len(data):
    b = data[pos]
    if b == 0x2C:
        frames += 1
        if pos + 10 > len(data):
            print(f"bad image descriptor at 0x{pos:x}")
            break
        desc = data[pos:pos + 10]
        left, top, w, h, flags = struct.unpack("<HHHHB", desc[1:])
        print(f"image#{frames} off=0x{pos:x} left={left} top={top} size={w}x{h} flags=0x{flags:02x}")
        pos += 10
        if flags & 0x80:
            lct_len = 3 * (2 ** ((flags & 0x07) + 1))
            print(f"  local_color_table offset=0x{pos:x} length={lct_len}")
            pos += lct_len
        if pos >= len(data):
            break
        lzw_min = data[pos]
        pos += 1
        payload = bytearray()
        while pos < len(data):
            n = data[pos]
            pos += 1
            if n == 0:
                break
            payload.extend(data[pos:pos + n])
            pos += n
        print(f"  lzw_min={lzw_min} compressed_payload={len(payload)}")
    elif b == 0x21:
        if pos + 1 >= len(data):
            break
        label = data[pos + 1]
        start = pos
        pos += 2
        payload = bytearray()
        while pos < len(data):
            n = data[pos]
            pos += 1
            if n == 0:
                break
            payload.extend(data[pos:pos + n])
            pos += n
        print(f"extension label=0x{label:02x} off=0x{start:x} payload_len={len(payload)}")
        if label == 0xFE:
            comments.append(bytes(payload))
        elif label == 0xFF:
            apps.append(bytes(payload))
    elif b == 0x3B:
        print(f"trailer off=0x{pos:x}; trailing={len(data)-pos-1}")
        if pos + 1 < len(data):
            tail = data[pos + 1:]
            print(f"tail_sha256={hashlib.sha256(tail).hexdigest()} tail_head={tail[:80]!r}")
        break
    else:
        print(f"unknown byte 0x{b:02x} at 0x{pos:x}")
        break

for i, c in enumerate(comments, 1):
    print(f"comment#{i}: {c!r}")
for i, a in enumerate(apps, 1):
    print(f"app#{i}: {a!r}")

if Image is not None:
    im = Image.open(GIF)
    print(f"\n[*] PIL format={im.format} size={im.size} mode={im.mode} n_frames={getattr(im, 'n_frames', '?')}")
    for i, frame in enumerate(ImageSequence.Iterator(im)):
        fr = frame.convert("RGB")
        out = OUT / f"frame_{i:03d}.png"
        fr.save(out)
        print(f"frame {i}: mode={frame.mode} size={frame.size} duration={frame.info.get('duration')} png={out}")
    im.seek(0)
    idx = im.convert("P")
    pix = list(idx.getdata())
    print(f"palette indices: unique={len(set(pix))} min={min(pix)} max={max(pix)}")
    planes = {
        "idx_lsb": [p & 1 for p in pix],
        "idx_bit1": [(p >> 1) & 1 for p in pix],
        "idx_bit2": [(p >> 2) & 1 for p in pix],
        "idx_bit3": [(p >> 3) & 1 for p in pix],
    }
    w, h = idx.size
    for name, bits in planes.items():
        out = OUT / f"{name}.pbm"
        with out.open("wb") as f:
            f.write(f"P4\n{w} {h}\n".encode())
            for y in range(h):
                row = bits[y*w:(y+1)*w]
                for x in range(0, w, 8):
                    byte = 0
                    for bit in row[x:x+8]:
                        byte = (byte << 1) | (0 if bit else 1)
                    byte <<= max(0, 8 - len(row[x:x+8]))
                    f.write(bytes([byte]))
        print(f"bitplane {name}: ones={sum(bits)} pbm={out}")
