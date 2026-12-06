#!/usr/bin/env python3
import argparse
import json
import re
import struct
import zlib
from pathlib import Path

FLAG_RE = re.compile(rb"(grey|gray|flag|NHNC|ctf)\{[^}\r\n]{1,180}\}", re.I)
TEXT_RE = re.compile(rb"[\x09\x0a\x0d\x20-\x7e]{12,}")


def bits_to_bytes(bits, msb=True):
    out = bytearray()
    n = len(bits) - len(bits) % 8
    for i in range(0, n, 8):
        b = bits[i:i + 8]
        if msb:
            v = 0
            for x in b:
                v = (v << 1) | x
        else:
            v = sum(x << j for j, x in enumerate(b))
        out.append(v)
    return bytes(out)


def summarize_bytes(label, data, outdir):
    rec = {"label": label, "len": len(data), "sha256_prefix": ""}
    hits = [m.group(0).decode("latin1", "replace") for m in FLAG_RE.finditer(data)]
    texts = [m.group(0)[:180].decode("latin1", "replace") for m in TEXT_RE.finditer(data[:300000])]
    if hits:
        rec["flag_hits"] = hits
    if texts:
        rec["text_hits"] = texts[:20]
    if hits or texts:
        (outdir / f"{label}.bin").write_bytes(data[:200000])
    return rec


def png_unfilter(raw, width, height, bpp):
    stride = width * bpp
    out = bytearray()
    pos = 0
    filters = []
    for _ in range(height):
        f = raw[pos]
        pos += 1
        row = bytearray(raw[pos:pos + stride])
        pos += stride
        prev = out[-stride:] if len(out) >= stride else bytes(stride)
        for i in range(stride):
            left = row[i - bpp] if i >= bpp else 0
            up = prev[i]
            ul = prev[i - bpp] if i >= bpp else 0
            if f == 1:
                row[i] = (row[i] + left) & 255
            elif f == 2:
                row[i] = (row[i] + up) & 255
            elif f == 3:
                row[i] = (row[i] + ((left + up) >> 1)) & 255
            elif f == 4:
                p = left + up - ul
                pa, pb, pc = abs(p - left), abs(p - up), abs(p - ul)
                pred = left if pa <= pb and pa <= pc else up if pb <= pc else ul
                row[i] = (row[i] + pred) & 255
        filters.append(f)
        out.extend(row)
    return bytes(out), filters


def scan_png(path, outdir):
    data = path.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return []
    off = 8
    idat = bytearray()
    ihdr = None
    chunks = []
    while off + 12 <= len(data):
        ln = struct.unpack(">I", data[off:off + 4])[0]
        typ = data[off + 4:off + 8]
        body = data[off + 8:off + 8 + ln]
        chunks.append((typ.decode("latin1"), ln))
        if typ == b"IHDR":
            ihdr = struct.unpack(">IIBBBBB", body)
        if typ == b"IDAT":
            idat.extend(body)
        off += 12 + ln
        if typ == b"IEND":
            break
    if not ihdr:
        return []
    width, height, depth, ctype, comp, filt, interlace = ihdr
    bpp = {6: 4, 2: 3, 0: 1, 4: 2}.get(ctype)
    records = [{"kind": "png_info", "width": width, "height": height, "depth": depth, "ctype": ctype, "chunks": chunks}]
    inflated = zlib.decompress(bytes(idat))
    records.append(summarize_bytes(f"{path.stem}.png_inflated", inflated, outdir))
    if depth == 8 and bpp and not interlace:
        pix, filters = png_unfilter(inflated, width, height, bpp)
        records.append({"kind": "png_filters", "counts": {str(i): filters.count(i) for i in range(5)}})
        records.append(summarize_bytes(f"{path.stem}.png_unfiltered_rgba", pix, outdir))
        channels = ["R", "G", "B", "A"][:bpp]
        for c, name in enumerate(channels):
            vals = pix[c::bpp]
            records.append(summarize_bytes(f"{path.stem}.png_{name}_values", vals, outdir))
            for bit in range(8):
                bits = [(v >> bit) & 1 for v in vals]
                records.append(summarize_bytes(f"{path.stem}.png_{name}_bit{bit}_msb", bits_to_bytes(bits, True), outdir))
                records.append(summarize_bytes(f"{path.stem}.png_{name}_bit{bit}_lsb", bits_to_bytes(bits, False), outdir))
    return records


def jpeg_entropy_scan(path, outdir):
    # Byte/bit stream scan of compressed payloads. This does not decode DCT coefficients, but
    # catches appended/marker-adjacent payloads and simple JSteg-like low-bit byte streams.
    data = path.read_bytes()
    records = []
    records.append(summarize_bytes(f"{path.stem}.raw_file", data, outdir))
    for bit in range(2):
        bits = [(b >> bit) & 1 for b in data]
        records.append(summarize_bytes(f"{path.stem}.file_byte_bit{bit}_msb", bits_to_bytes(bits, True), outdir))
        records.append(summarize_bytes(f"{path.stem}.file_byte_bit{bit}_lsb", bits_to_bytes(bits, False), outdir))
    return records


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    all_records = []
    for f in args.files:
        p = Path(f)
        recs = scan_png(p, outdir) if p.suffix.lower() == ".png" else jpeg_entropy_scan(p, outdir)
        all_records.append({"file": str(p), "records": recs})
    (outdir / "raw_visual_streams_report.json").write_text(json.dumps(all_records, indent=2), encoding="utf-8")
    print(json.dumps(all_records, indent=2)[:12000])


if __name__ == "__main__":
    main()
