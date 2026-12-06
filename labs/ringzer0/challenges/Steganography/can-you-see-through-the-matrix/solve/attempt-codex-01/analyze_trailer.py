#!/usr/bin/env python3
import collections
import math
import os
import struct
import zlib

ROOT = os.path.dirname(__file__)
BMP = os.path.join(ROOT, "extracted", "2cb9df9898e55fd0ad829dc202ddbd1c.bmp")
OUT = os.path.join(ROOT, "analysis")
os.makedirs(OUT, exist_ok=True)

with open(BMP, "rb") as f:
    blob = f.read()

file_size = struct.unpack_from("<I", blob, 2)[0]
pixel_offset = struct.unpack_from("<I", blob, 10)[0]
width, height_signed, _planes, bpp = struct.unpack_from("<iiHH", blob, 18)
height = abs(height_signed)
row_stride = ((width * bpp + 31) // 32) * 4
end_pixels = pixel_offset + row_stride * height
trailer = blob[end_pixels:]
print(f"declared_file_size={file_size} actual={len(blob)} pixel_end={end_pixels} trailer_len={len(trailer)}")
print(f"trailer_crc32={zlib.crc32(trailer):08x}")

with open(os.path.join(OUT, "bmp_trailer.bin"), "wb") as f:
    f.write(trailer)

counter = collections.Counter(trailer)
entropy = -sum((n / len(trailer)) * math.log2(n / len(trailer)) for n in counter.values()) if trailer else 0
print(f"entropy={entropy:.4f} unique={len(counter)} top={counter.most_common(12)}")

for needle in [b"FLAG-", b"FLAG", b"flag", b"PK\x03\x04", b"\x89PNG", b"BM", b"JFIF", b"zlib", b"IDAT"]:
    pos = trailer.find(needle)
    print(f"needle {needle!r}: {pos}")

for w, h, depth in [
    (1280, 496, 1),
    (1280, 496, 8),
    (1280, 900, 1),
    (800, 793, 1),
    (640, 496, 2),
]:
    pass

# Render the trailer as monochrome bitmaps for common widths.
bits = []
for byte in trailer:
    for bit in range(7, -1, -1):
        bits.append((byte >> bit) & 1)

try:
    from PIL import Image
except Exception as e:
    print(f"PIL unavailable: {e}")
    raise SystemExit

for width_guess in [248, 256, 310, 320, 496, 512, 620, 640, 992, 1024, 1240, 1280, 1984, 2048, 2480, 2560, 900, 800, 400]:
    rows = len(bits) // width_guess
    if rows <= 0:
        continue
    data = bytearray(255 if b else 0 for b in bits[:rows * width_guess])
    img = Image.frombytes("L", (width_guess, rows), bytes(data))
    path = os.path.join(OUT, f"trailer_bits_w{width_guess}.png")
    img.save(path)
    print(path)

for width_guess in [248, 256, 310, 320, 496, 512, 620, 640, 992, 1024, 1240, 1280, 1984, 2048, 2480, 2560, 900, 800, 400]:
    rows = len(trailer) // width_guess
    if rows <= 0:
        continue
    img = Image.frombytes("L", (width_guess, rows), trailer[:rows * width_guess])
    path = os.path.join(OUT, f"trailer_gray_w{width_guess}.png")
    img.save(path)
    print(path)
    # Transposed views are useful when raw bytes encode columns instead of rows.
    tpath = os.path.join(OUT, f"trailer_gray_w{width_guess}_transpose.png")
    img.transpose(Image.Transpose.TRANSPOSE).save(tpath)
    print(tpath)
