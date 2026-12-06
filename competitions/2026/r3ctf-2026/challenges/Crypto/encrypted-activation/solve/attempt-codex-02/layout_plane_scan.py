#!/usr/bin/env python3
import argparse
import re
import struct
from pathlib import Path

from PIL import Image

FLAG_RE = re.compile(rb"(?:grey|r3ctf|R3CTF|flag)\{[^}\r\n]{1,120}\}")

LVL0_N = 622
LVL1_N = 1024
KSK_T = 2
LWE_WORDS = 2 + LVL0_N + 1
BSK_ROWS = LVL0_N
BSK_RGSW = 3
GLWE_WORDS = 2 + 3 * 512


def u64s(path):
    data = path.read_bytes()
    if len(data) % 8:
        raise ValueError(f"{path} size not u64 aligned")
    return list(struct.unpack("<" + "Q" * (len(data) // 8), data))


def save_bits(bits, width, path):
    height = (len(bits) + width - 1) // width
    pixels = bytearray(width * height)
    for i, b in enumerate(bits):
        pixels[i] = 255 if b else 0
    Image.frombytes("L", (width, height), bytes(pixels)).save(path)


def pack_bits(bits):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        for b in bits[i : i + 8]:
            v = (v << 1) | b
        out.append(v)
    return bytes(out)


def scan_plane(label, bits, width, out_dir, lines):
    save_bits(bits, width, out_dir / f"{label}.png")
    raw = pack_bits(bits)
    (out_dir / f"{label}.bits_as_bytes.bin").write_bytes(raw)
    hits = FLAG_RE.findall(raw) + FLAG_RE.findall(pack_bits([1 - b for b in bits]))
    ones = sum(bits)
    lines.append(f"{label}: n={len(bits)} width={width} ones={ones} ratio={ones/(len(bits) or 1):.6f} hits={hits!r}")


def parse_ksk(words):
    off = 0
    header = words[:3]
    off = 3
    rows = []
    for _ in range(LVL1_N):
        row_len = words[off]
        off += 1
        row = []
        for _j in range(row_len):
            dim, q = words[off], words[off + 1]
            a = words[off + 2 : off + 2 + dim]
            b = words[off + 2 + dim]
            off += 2 + dim + 1
            row.append((q, a, b))
        rows.append(row)
    return header, rows, off


def parse_bsk(words):
    off = 0
    header = words[:3]
    off = 3
    rows = []
    for _ in range(BSK_ROWS):
        rgsw_len = words[off]
        off += 1
        rgsw = []
        for _part in range(rgsw_len):
            k, n = words[off], words[off + 1]
            vals = words[off + 2 : off + 2 + (k + 1) * n]
            off += 2 + (k + 1) * n
            rgsw.append(vals)
        rows.append(rgsw)
    return header, rows, off


def ksk_planes(path, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    header, rows, off = parse_ksk(u64s(path))
    lines = [f"KSK header={header} parsed_words={off}"]
    bodies = [[rows[i][j][2] for j in range(KSK_T)] for i in range(LVL1_N)]
    for bit in [0, 1, 2, 3, 12, 24, 31, 32, 40, 48, 52, 60, 61, 62, 63]:
        bits = [((bodies[i][j] >> bit) & 1) for i in range(LVL1_N) for j in range(KSK_T)]
        scan_plane(f"ksk_body_bit{bit}", bits, KSK_T, out_dir, lines)
    for col in [0, 1, 2, 3, 8, 16, 32, 64, 128, 256, 512, 621]:
        vals = [[rows[i][j][1][col] for j in range(KSK_T)] for i in range(LVL1_N)]
        for bit in [0, 1, 7, 31, 63]:
            bits = [((vals[i][j] >> bit) & 1) for i in range(LVL1_N) for j in range(KSK_T)]
            scan_plane(f"ksk_a{col}_bit{bit}", bits, KSK_T, out_dir, lines)
    return "\n".join(lines) + "\n"


def bsk_planes(path, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    header, rows, off = parse_bsk(u64s(path))
    lines = [f"BSK header={header} parsed_words={off}"]
    # For each lvl0 row and each of 3 RGSW parts, inspect coefficient 0 and
    # small diagonal-ish coefficients across the serialized GLWE blocks.
    for coeff in [0, 1, 2, 3, 16, 64, 128, 256, 511]:
        for bit in [0, 1, 7, 31, 52, 60, 63]:
            bits = []
            for r in range(BSK_ROWS):
                for part in range(BSK_RGSW):
                    vals = rows[r][part]
                    # vals layout: a0[512], a1[512], body[512]
                    bits.append((vals[1024 + coeff] >> bit) & 1)
            scan_plane(f"bsk_body_coeff{coeff}_bit{bit}", bits, BSK_RGSW, out_dir, lines)
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", type=Path)
    ap.add_argument("out", type=Path)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    report = []
    report.append(ksk_planes(args.inputs / "setup" / "ksk.bin.original", args.out / "ksk"))
    report.append(bsk_planes(args.inputs / "setup" / "bsk.bin.original", args.out / "bsk"))
    (args.out / "layout_plane_report.txt").write_text("\n".join(report), encoding="utf-8")


if __name__ == "__main__":
    main()
