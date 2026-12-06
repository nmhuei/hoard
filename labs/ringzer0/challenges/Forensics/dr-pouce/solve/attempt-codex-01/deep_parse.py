#!/usr/bin/env python3
from pathlib import Path
import re
import struct
import zlib

BASE = Path("/work/solve/attempt-codex-01/extract")
JPG = BASE / "DR_Pouce.jpg"
PDF = BASE / "DR_Pouce.pdf"

TYPES = {
    1: (1, "B"),
    2: (1, "s"),
    3: (2, "H"),
    4: (4, "I"),
    5: (8, "II"),
    7: (1, "B"),
    9: (4, "i"),
    10: (8, "ii"),
}


def read_exif_segment(jpg):
    data = jpg.read_bytes()
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9):
            i += 2
            continue
        size = int.from_bytes(data[i + 2 : i + 4], "big")
        seg = data[i + 4 : i + 2 + size]
        if marker == 0xE1 and seg.startswith(b"Exif\x00\x00"):
            return seg[6:]
        i += 2 + size
    return b""


def parse_ifd(tiff, offset, endian):
    count = struct.unpack_from(endian + "H", tiff, offset)[0]
    entries = {}
    p = offset + 2
    for _ in range(count):
        tag, typ, n, raw = struct.unpack_from(endian + "HHI4s", tiff, p)
        p += 12
        size, fmt = TYPES.get(typ, (1, "B"))
        total = size * n
        value = raw if total <= 4 else tiff[struct.unpack(endian + "I", raw)[0] : struct.unpack(endian + "I", raw)[0] + total]
        entries[tag] = (typ, n, value)
    nxt = struct.unpack_from(endian + "I", tiff, p)[0]
    return entries, nxt


def decode_value(typ, n, value, endian):
    size, fmt = TYPES.get(typ, (1, "B"))
    if typ == 2:
        return value.rstrip(b"\x00").decode("latin1", "replace")
    if typ == 5:
        vals = []
        for i in range(n):
            a, b = struct.unpack_from(endian + "II", value, i * 8)
            vals.append(a / b if b else None)
        return vals
    if typ == 10:
        vals = []
        for i in range(n):
            a, b = struct.unpack_from(endian + "ii", value, i * 8)
            vals.append(a / b if b else None)
        return vals
    if typ in (3, 4, 9):
        return list(struct.unpack(endian + fmt * n, value[: size * n]))
    if typ in (1, 7):
        return list(value[:n])
    return value.hex()


def dms_to_decimal(vals, ref):
    if not vals or len(vals) < 3:
        return None
    dec = vals[0] + vals[1] / 60 + vals[2] / 3600
    if ref in ("S", "W"):
        dec = -dec
    return dec


def exif():
    tiff = read_exif_segment(JPG)
    print("## EXIF")
    if not tiff:
        print("no exif")
        return
    endian = ">" if tiff[:2] == b"MM" else "<"
    first_ifd = struct.unpack_from(endian + "I", tiff, 4)[0]
    ifd0, _ = parse_ifd(tiff, first_ifd, endian)
    tag_names = {
        0x010F: "Make",
        0x0110: "Model",
        0x0131: "Software",
        0x0132: "ModifyDate",
        0x8769: "ExifIFD",
        0x8825: "GPSIFD",
    }
    for tag, val in sorted(ifd0.items()):
        print(f"IFD0 {tag_names.get(tag, hex(tag))}: {decode_value(*val, endian)}")
    for ptr_tag, label in [(0x8769, "Exif"), (0x8825, "GPS")]:
        if ptr_tag in ifd0:
            off = decode_value(*ifd0[ptr_tag], endian)[0]
            sub, _ = parse_ifd(tiff, off, endian)
            print(f"## {label} IFD")
            decoded = {}
            for tag, val in sorted(sub.items()):
                decoded[tag] = decode_value(*val, endian)
                print(f"{label} {hex(tag)}: {decoded[tag]}")
            if label == "GPS":
                lat = dms_to_decimal(decoded.get(2), decoded.get(1))
                lon = dms_to_decimal(decoded.get(4), decoded.get(3))
                print(f"GPS_DECIMAL: {lat}, {lon}")


def pdf():
    print("## PDF")
    raw = PDF.read_bytes()
    print(raw[:80])
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S):
        stream = m.group(1)
        for name, payload in [("raw", stream)]:
            try:
                text = zlib.decompress(payload)
                print("STREAM_DEFLATE", len(text))
                print(text[:4000].decode("latin1", "replace"))
            except Exception:
                pass
    for token in re.findall(rb"[\x20-\x7e]{5,}", raw):
        print("PDF_STR", token.decode("latin1", "replace"))


exif()
pdf()
