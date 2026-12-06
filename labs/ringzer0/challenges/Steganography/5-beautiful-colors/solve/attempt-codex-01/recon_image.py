#!/usr/bin/env python3
from __future__ import annotations

import binascii
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
ATTEMPT = Path(__file__).resolve().parent
HANDOUT = ROOT / "handout" / "bf581c561411f3e3aeeb45e93a3880e9.zip"
WORK = ATTEMPT / "work"


def run(cmd: list[str]) -> str:
    try:
        return subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT)
    except Exception as exc:
        return f"[failed {cmd!r}: {exc}]"


def printable(data: bytes) -> str:
    return "".join(chr(b) if 32 <= b < 127 or b in (10, 13, 9) else "." for b in data)


def bits_to_bytes(bits: list[int]) -> bytes:
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        for b in bits[i : i + 8]:
            v = (v << 1) | b
        out.append(v)
    return bytes(out)


def interesting(label: str, data: bytes) -> None:
    text = printable(data[:4096])
    hits = re.findall(r"FLAG-[A-Za-z0-9_\-{}]+|flag[-{][A-Za-z0-9_\-{}]+|[A-Za-z0-9+/=]{16,}", text)
    if hits:
        print(f"\n[{label}] candidate text hits:")
        for hit in hits[:20]:
            print(hit)


def image_probes(path: Path) -> None:
    im = Image.open(path).convert("RGBA")
    print(f"\nimage={path.name} size={im.size} mode={im.mode}")
    pixels = list(im.getdata())
    chans = ["R", "G", "B", "A"]

    # Save individual channels and bit planes for visual/manual inspection.
    for ci, cname in enumerate(chans[:3]):
        channel = Image.new("L", im.size)
        channel.putdata([p[ci] for p in pixels])
        channel.save(ATTEMPT / f"{path.stem}_{cname}.png")
        for bit in range(8):
            plane = Image.new("L", im.size)
            plane.putdata([255 if (p[ci] >> bit) & 1 else 0 for p in pixels])
            plane.save(ATTEMPT / f"{path.stem}_{cname}_bit{bit}.png")

    # Common LSB streams: RGB/R/G/B, row-major, MSB byte packing.
    streams: dict[str, list[int]] = {
        "rgb_lsb": [],
        "r_lsb": [],
        "g_lsb": [],
        "b_lsb": [],
    }
    for p in pixels:
        streams["rgb_lsb"].extend([p[0] & 1, p[1] & 1, p[2] & 1])
        streams["r_lsb"].append(p[0] & 1)
        streams["g_lsb"].append(p[1] & 1)
        streams["b_lsb"].append(p[2] & 1)
    for label, bits in streams.items():
        data = bits_to_bytes(bits)
        out = ATTEMPT / f"{path.stem}_{label}.bin"
        out.write_bytes(data)
        print(f"{label}: {binascii.hexlify(data[:32]).decode()} {printable(data[:96])!r}")
        interesting(label, data)


def main() -> int:
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)

    print(f"handout={HANDOUT}")
    print(run(["file", str(HANDOUT)]).strip())
    with zipfile.ZipFile(HANDOUT) as zf:
        print("zip entries:")
        for info in zf.infolist():
            print(f"  {info.filename} size={info.file_size} crc={info.CRC:08x}")
        zf.extractall(WORK)

    for path in sorted(p for p in WORK.rglob("*") if p.is_file()):
        print(f"\n== {path.relative_to(WORK)} ==")
        print(run(["file", str(path)]).strip())
        print(run(["exiftool", str(path)]).strip())
        data = path.read_bytes()
        interesting(path.name + ":raw", data)
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".bmp", ".gif"}:
            image_probes(path)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
