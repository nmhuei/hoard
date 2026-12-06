#!/usr/bin/env python3
from pathlib import Path

data = (Path(__file__).resolve().parent / "proton_files" / "of.img").read_bytes()
out = Path(__file__).resolve().parent / "disk_extract" / "carved"
out.mkdir(parents=True, exist_ok=True)

def carve_pngs():
    sig = b"\x89PNG\r\n\x1a\n"
    pos = -1
    i = 0
    while True:
        pos = data.find(sig, pos + 1)
        if pos < 0:
            break
        end = data.find(b"IEND", pos)
        if end < 0:
            continue
        end += 8
        blob = data[pos:end]
        p = out / f"png_{i}_{pos:x}.png"
        p.write_bytes(blob)
        print(f"PNG {i} {pos:#x} size={len(blob)} {p}")
        i += 1

def carve_zips():
    sig = b"PK\x03\x04"
    pos = -1
    i = 0
    while True:
        pos = data.find(sig, pos + 1)
        if pos < 0:
            break
        eocd = data.find(b"PK\x05\x06", pos)
        if eocd < 0:
            continue
        size = eocd + 22 + int.from_bytes(data[eocd+20:eocd+22], "little") - pos
        if 20 <= size <= 20_000_000:
            p = out / f"zip_{i}_{pos:x}.zip"
            p.write_bytes(data[pos:pos+size])
            print(f"ZIP {i} {pos:#x} size={size} {p}")
            i += 1

carve_pngs()
carve_zips()
