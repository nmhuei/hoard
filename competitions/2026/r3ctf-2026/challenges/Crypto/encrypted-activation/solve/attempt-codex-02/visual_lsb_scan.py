#!/usr/bin/env python3
import argparse
import math
import os
import re
import struct
from collections import Counter
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    Image = None

FLAG_RE = re.compile(rb"(?:grey|r3ctf|R3CTF|flag)\{[^}\r\n]{1,120}\}")
PRINTABLE = set(range(32, 127)) | {9, 10, 13}


def bytes_from_bits(bits):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        for b in bits[i : i + 8]:
            v = (v << 1) | b
        out.append(v)
    return bytes(out)


def ascii_runs(data, min_len=8):
    runs = []
    start = None
    for i, b in enumerate(data):
        if b in PRINTABLE:
            if start is None:
                start = i
        elif start is not None:
            if i - start >= min_len:
                runs.append((start, data[start:i]))
            start = None
    if start is not None and len(data) - start >= min_len:
        runs.append((start, data[start:]))
    return runs


def best_square_dims(n):
    root = int(math.sqrt(n))
    for w in range(root, 0, -1):
        if n % w == 0:
            return w, n // w
    return root, math.ceil(n / max(root, 1))


def save_plane_image(bits, out_path, width=None):
    if Image is None:
        return False
    n = len(bits)
    if width is None:
        width, height = best_square_dims(n)
    else:
        height = math.ceil(n / width)
    pixels = bytearray(width * height)
    for i, bit in enumerate(bits[: width * height]):
        pixels[i] = 255 if bit else 0
    img = Image.frombytes("L", (width, height), bytes(pixels))
    img.save(out_path)
    return True


def bit_stats(bits):
    c = Counter(bits)
    total = len(bits) or 1
    return f"zeros={c[0]} ones={c[1]} one_ratio={c[1]/total:.6f}"


def scan_file(path, out_dir, max_stream=2_000_000):
    out_dir.mkdir(parents=True, exist_ok=True)
    data = path.read_bytes()
    rel = path.name.replace(".", "_")
    report = []
    report.append(f"== {path} ==")
    report.append(f"size={len(data)}")
    report.append(f"byte_hist_top={Counter(data).most_common(8)}")

    # Raw byte bit planes, interpreted as image masks and LSB streams.
    for bit in range(8):
        bits = [(b >> bit) & 1 for b in data]
        report.append(f"byte_bit{bit}: {bit_stats(bits)}")
        if bit in (0, 1, 7):
            save_plane_image(bits[:max_stream], out_dir / f"{rel}.byte_bit{bit}.png")
        stream = bytes_from_bits(bits)
        hits = FLAG_RE.findall(stream)
        if hits:
            report.append(f"FLAG_HITS byte_bit{bit}: {[h.decode('latin1') for h in hits]}")
        runs = ascii_runs(stream, 12)[:10]
        if runs:
            report.append(f"ascii byte_bit{bit}: " + " | ".join(f"{off}:{txt[:80]!r}" for off, txt in runs))
        (out_dir / f"{rel}.byte_bit{bit}.bin").write_bytes(stream[:max_stream])

    # Treat key files as packed unsigned integer arrays; extract low bit planes.
    for width, fmt_chars in [(4, ("<I", ">I")), (8, ("<Q", ">Q"))]:
        if len(data) < width:
            continue
        usable = len(data) - (len(data) % width)
        for fmt in fmt_chars:
            endian_name = "le" if fmt[0] == "<" else "be"
            vals = [v[0] for v in struct.iter_unpack(fmt, data[:usable])]
            for bit in range(4):
                plane = [((v >> bit) & 1) for v in vals]
                label = f"u{width*8}{endian_name}_bit{bit}"
                report.append(f"{label}: {bit_stats(plane)}")
                if bit == 0:
                    save_plane_image(plane[:max_stream], out_dir / f"{rel}.{label}.png")
                stream = bytes_from_bits(plane)
                hits = FLAG_RE.findall(stream)
                if hits:
                    report.append(f"FLAG_HITS {label}: {[h.decode('latin1') for h in hits]}")
                runs = ascii_runs(stream, 12)[:8]
                if runs:
                    report.append(f"ascii {label}: " + " | ".join(f"{off}:{txt[:80]!r}" for off, txt in runs))
                (out_dir / f"{rel}.{label}.bin").write_bytes(stream[:max_stream])

    return "\n".join(report) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", type=Path)
    ap.add_argument("out", type=Path)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    reports = []
    for path in sorted(args.inputs.rglob("*")):
        if path.is_file() and path.name not in {"task.py", "fhe_core.py"}:
            reports.append(scan_file(path, args.out / path.name))
    (args.out / "visual_lsb_report.txt").write_text("\n".join(reports), encoding="utf-8")


if __name__ == "__main__":
    main()
