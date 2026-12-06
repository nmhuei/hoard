#!/usr/bin/env python3
import argparse
import math
import re
from pathlib import Path

from PIL import Image

FLAG_RE = re.compile(rb"(?:grey|r3ctf|R3CTF|flag)\{[^}\r\n]{1,120}\}", re.I)


def pack_bits(bits, reverse=False):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        chunk = bits[i : i + 8]
        if reverse:
            chunk = chunk[::-1]
        for b in chunk:
            v = (v << 1) | b
        out.append(v)
    return bytes(out)


def render(bits, width, path, max_pixels=1_000_000):
    bits = bits[:max_pixels]
    height = math.ceil(len(bits) / width)
    pixels = bytearray(width * height)
    for i, b in enumerate(bits):
        pixels[i] = 255 if b else 0
    Image.frombytes("L", (width, height), bytes(pixels)).save(path)


def score_period(bits, width, max_rows=4096):
    rows = min(len(bits) // width, max_rows)
    if rows <= 1:
        return 0.0, 0.0
    sample = bits[: rows * width]
    row_means = [sum(sample[r * width : (r + 1) * width]) / width for r in range(rows)]
    col_means = [sum(sample[c + r * width] for r in range(rows)) / rows for c in range(width)]
    row_span = max(row_means) - min(row_means)
    col_span = max(col_means) - min(col_means)
    return row_span, col_span


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", type=Path)
    ap.add_argument("out", type=Path)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    widths = [128, 256, 512, 622, 1024, 1536, 2048]
    lines = []
    for path in sorted((args.inputs / "setup").glob("*.bin.original")) + [args.inputs / "lut"]:
        data = path.read_bytes()
        stem = path.name.replace(".", "_")
        # LSB-plane lane: render only low/significant byte planes; full
        # all-bit stats already live in visual_lsb_report.txt.
        for bit in [0, 1, 2, 7]:
            bits = [(b >> bit) & 1 for b in data]
            raw_a = pack_bits(bits)
            raw_b = pack_bits(bits, reverse=True)
            hits = FLAG_RE.findall(raw_a) + FLAG_RE.findall(raw_b)
            for inv in [False, True]:
                invbits = [1 - b for b in bits] if inv else bits
                invname = "inv" if inv else "raw"
                scored = []
                for width in widths:
                    row_span, col_span = score_period(invbits, width)
                    scored.append((row_span + col_span, row_span, col_span, width))
                scored.sort(reverse=True)
                best = scored[:4]
                lines.append(f"{stem} bit{bit} {invname}: hits={hits!r} best_periods={best}")
                for _, _, _, width in best[:1]:
                    out_path = args.out / f"{stem}.bit{bit}.{invname}.w{width}.png"
                    render(invbits, width, out_path)
    (args.out / "dimension_sweep_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
