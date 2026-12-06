#!/usr/bin/env python3
import argparse
import itertools
import json
import math
import os
import re
import struct
import subprocess
import sys
import zlib
from pathlib import Path


FLAG_RE = re.compile(rb"(grey|gray|flag|NHNC|ctf)\{[^}\r\n]{1,160}\}", re.I)
TEXT_RE = re.compile(rb"[\x09\x0a\x0d\x20-\x7e]{8,}")


def load_image(path):
    try:
        from PIL import Image
        im = Image.open(path)
        im.load()
        return im.convert("RGBA")
    except Exception as e:
        raise SystemExit(f"cannot load {path}: {e}")


def bits_to_bytes(bits, msb_first=True):
    out = bytearray()
    n = len(bits) - (len(bits) % 8)
    for i in range(0, n, 8):
        v = 0
        group = bits[i:i + 8]
        if msb_first:
            for b in group:
                v = (v << 1) | b
        else:
            for j, b in enumerate(group):
                v |= b << j
        out.append(v)
    return bytes(out)


def printable_score(data):
    if not data:
        return 0.0
    sample = data[:4096]
    good = sum(1 for c in sample if c in (9, 10, 13) or 32 <= c <= 126)
    return good / len(sample)


def scan_stream(name, bits, outdir, max_dump=8192):
    records = []
    for endian in (True, False):
        data = bits_to_bytes(bits, endian)
        label = f"{name}.{'msb' if endian else 'lsb'}"
        hits = []
        for m in FLAG_RE.finditer(data):
            hits.append({"kind": "flagish", "offset": m.start(), "value": m.group(0).decode("latin1", "replace")})
        for m in TEXT_RE.finditer(data[:200000]):
            s = m.group(0)
            if len(s) >= 16:
                hits.append({"kind": "text", "offset": m.start(), "value": s[:200].decode("latin1", "replace")})
        score = printable_score(data)
        if hits or score > 0.65:
            dump_path = outdir / f"{label}.bin"
            dump_path.write_bytes(data[:max_dump])
        records.append({"stream": label, "bytes": len(data), "printable_score": round(score, 4), "hits": hits[:20]})
    return records


def save_plane_pbm(width, height, bits, outpath):
    # PBM P4: one bit per pixel, 1=black. Invert so LSB=1 appears black.
    rows = []
    for y in range(height):
        row = bits[y * width:(y + 1) * width]
        packed = bytearray()
        for i in range(0, width, 8):
            v = 0
            for b in row[i:i + 8]:
                v = (v << 1) | (1 if b else 0)
            v <<= max(0, 8 - len(row[i:i + 8]))
            packed.append(v)
        rows.append(bytes(packed))
    outpath.write_bytes(f"P4\n{width} {height}\n".encode() + b"".join(rows))


def lsb_records_for_image(path, outdir):
    im = load_image(path)
    w, h = im.size
    pixels = list(im.getdata())
    rgba = list(zip(*pixels))
    channel_names = ["R", "G", "B", "A"]
    records = [{"image": str(path), "mode": im.mode, "width": w, "height": h}]

    channel_bits = {}
    for ci, cname in enumerate(channel_names):
        vals = rgba[ci]
        for bit in range(4):
            bits = [(v >> bit) & 1 for v in vals]
            key = f"{path.stem}.{cname}.bit{bit}.row"
            channel_bits[key] = bits
            if bit == 0:
                save_plane_pbm(w, h, bits, outdir / f"{key}.pbm")
            records.extend(scan_stream(key, bits, outdir))
            col_bits = []
            for x in range(w):
                for y in range(h):
                    col_bits.append(bits[y * w + x])
            records.extend(scan_stream(f"{path.stem}.{cname}.bit{bit}.col", col_bits, outdir))

    for bit in range(2):
        rgb_interleaved = []
        bgr_interleaved = []
        for pix in pixels:
            rgb_interleaved.extend([(pix[0] >> bit) & 1, (pix[1] >> bit) & 1, (pix[2] >> bit) & 1])
            bgr_interleaved.extend([(pix[2] >> bit) & 1, (pix[1] >> bit) & 1, (pix[0] >> bit) & 1])
        records.extend(scan_stream(f"{path.stem}.RGB.bit{bit}.interleaved", rgb_interleaved, outdir))
        records.extend(scan_stream(f"{path.stem}.BGR.bit{bit}.interleaved", bgr_interleaved, outdir))

    return records


def png_chunk_scan(path):
    data = Path(path).read_bytes()
    records = []
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return records
    off = 8
    while off + 12 <= len(data):
        ln = struct.unpack(">I", data[off:off + 4])[0]
        typ = data[off + 4:off + 8]
        body = data[off + 8:off + 8 + ln]
        records.append({"chunk": typ.decode("latin1"), "length": ln, "offset": off})
        for m in FLAG_RE.finditer(body):
            records[-1].setdefault("hits", []).append(m.group(0).decode("latin1", "replace"))
        off += 12 + ln
        if typ == b"IEND":
            break
    return records


def jpeg_marker_scan(path):
    data = Path(path).read_bytes()
    records = []
    for m in re.finditer(rb"\xff([\xe0-\xef\xfe])", data):
        marker = m.group(1)[0]
        pos = m.start()
        if pos + 4 <= len(data):
            ln = int.from_bytes(data[pos + 2:pos + 4], "big")
            body = data[pos + 4:pos + 2 + ln]
            rec = {"marker": hex(marker), "length": ln, "offset": pos}
            for hit in FLAG_RE.finditer(body):
                rec.setdefault("hits", []).append(hit.group(0).decode("latin1", "replace"))
            text = TEXT_RE.findall(body[:1000])
            if text:
                rec["text"] = [t[:120].decode("latin1", "replace") for t in text[:5]]
            records.append(rec)
    return records


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="+")
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    all_records = []
    for image in args.images:
        path = Path(image)
        rec = {"file": str(path), "container_png": png_chunk_scan(path), "container_jpeg": jpeg_marker_scan(path)}
        rec["lsb"] = lsb_records_for_image(path, outdir)
        all_records.append(rec)
    (outdir / "visual_lsb_report.json").write_text(json.dumps(all_records, indent=2), encoding="utf-8")
    for rec in all_records:
        print(f"== {rec['file']} ==")
        interesting = []
        for row in rec["lsb"]:
            if isinstance(row, dict) and row.get("hits"):
                interesting.append(row)
        print(f"interesting_streams={len(interesting)}")
        for row in interesting[:20]:
            print(json.dumps(row, ensure_ascii=False)[:500])


if __name__ == "__main__":
    main()
