#!/usr/bin/env python3
import os
import struct
import zlib

ROOT = os.path.dirname(__file__)
BMP = os.path.join(ROOT, "extracted", "2cb9df9898e55fd0ad829dc202ddbd1c.bmp")
OUT = os.path.join(ROOT, "analysis")
os.makedirs(OUT, exist_ok=True)


def ppm(path, width, height, rows):
    with open(path, "wb") as f:
        f.write(f"P6\n{width} {height}\n255\n".encode())
        for row in rows:
            f.write(row)


def pack_bits(bits):
    data = bytearray()
    for i in range(0, len(bits) - 7, 8):
        v = 0
        for b in bits[i:i + 8]:
            v = (v << 1) | b
        data.append(v)
    return bytes(data)


def scan_blob(name, data):
    hits = []
    for needle in [b"FLAG-", b"FLAG", b"flag", b"RingZer0", b"http", b"password"]:
        off = data.find(needle)
        if off >= 0:
            hits.append((needle.decode(errors="replace"), off, data[max(0, off - 40):off + 120]))
    if hits:
        print(f"[HIT] {name}")
        for needle, off, ctx in hits:
            print(f"  {needle}@{off}: {ctx!r}")
    return bool(hits)


with open(BMP, "rb") as f:
    blob = f.read()

if blob[:2] != b"BM":
    raise SystemExit("not a BMP")

file_size = struct.unpack_from("<I", blob, 2)[0]
pixel_offset = struct.unpack_from("<I", blob, 10)[0]
dib_size = struct.unpack_from("<I", blob, 14)[0]
width, height_signed, planes, bpp = struct.unpack_from("<iiHH", blob, 18)
height = abs(height_signed)
top_down = height_signed < 0
row_stride = ((width * bpp + 31) // 32) * 4
print(f"size={file_size} dib={dib_size} width={width} height={height} top_down={top_down} bpp={bpp} offset={pixel_offset} stride={row_stride}")

pixels = blob[pixel_offset:pixel_offset + row_stride * height]
scan_blob("whole_file", blob)
scan_blob("pixel_bytes", pixels)

rows_bgra = []
for y in range(height):
    src_y = y if top_down else height - 1 - y
    row = pixels[src_y * row_stride:src_y * row_stride + width * 4]
    rows_bgra.append(row)

channels = {"b": [], "g": [], "r": [], "a": []}
rgb_rows = []
alpha_rows = []
for row in rows_bgra:
    rgb = bytearray()
    alpha = bytearray()
    for i in range(0, len(row), 4):
        b, g, r, a = row[i:i + 4]
        channels["b"].append(b)
        channels["g"].append(g)
        channels["r"].append(r)
        channels["a"].append(a)
        rgb.extend([r, g, b])
        alpha.extend([a, a, a])
    rgb_rows.append(bytes(rgb))
    alpha_rows.append(bytes(alpha))

ppm(os.path.join(OUT, "rgb.ppm"), width, height, rgb_rows)
ppm(os.path.join(OUT, "alpha.ppm"), width, height, alpha_rows)
print("alpha unique first 20:", sorted(set(channels["a"]))[:20], "count", len(set(channels["a"])))

for cname, values in channels.items():
    data = bytes(values)
    scan_blob(f"channel_{cname}_raw", data)
    print(f"channel {cname}: min={min(values)} max={max(values)} unique={len(set(values))} crc={zlib.crc32(data):08x}")
    for bit in range(8):
        bits = [(v >> bit) & 1 for v in values]
        one_ratio = sum(bits) / len(bits)
        packed_msb = pack_bits(bits)
        packed_lsb = pack_bits(list(reversed(bits)))
        print(f"  bit{bit}: ones={one_ratio:.4f}")
        scan_blob(f"{cname}_bit{bit}_msbpack", packed_msb)
        scan_blob(f"{cname}_bit{bit}_revpack", packed_lsb)
        plane_rows = []
        k = 0
        for _y in range(height):
            row = bytearray()
            for _x in range(width):
                v = 255 if bits[k] else 0
                row.extend([v, v, v])
                k += 1
            plane_rows.append(bytes(row))
        ppm(os.path.join(OUT, f"{cname}_bit{bit}.ppm"), width, height, plane_rows)

orders = {
    "rgba": ["r", "g", "b", "a"],
    "rgb": ["r", "g", "b"],
    "bgra": ["b", "g", "r", "a"],
    "bgr": ["b", "g", "r"],
    "argb": ["a", "r", "g", "b"],
}
for name, order in orders.items():
    vals = []
    for idx in range(width * height):
        for c in order:
            vals.append(channels[c][idx])
    for bit in range(4):
        bits = [(v >> bit) & 1 for v in vals]
        scan_blob(f"{name}_interleaved_bit{bit}_msbpack", pack_bits(bits))
        scan_blob(f"{name}_interleaved_bit{bit}_revpack", pack_bits(list(reversed(bits))))
