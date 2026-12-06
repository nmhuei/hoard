#!/usr/bin/env python3
from pathlib import Path
import re
import struct
import zipfile
import zlib

ROOT = Path("/work")
ZIP = ROOT / "handout" / "6a613824f82f8be411884a09e4689e84.zip"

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


def zip_member(name):
    with zipfile.ZipFile(ZIP) as zf:
        return zf.read(name)


def read_exif_segment(data):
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
    raise SystemExit("no EXIF segment")


def parse_ifd(tiff, offset, endian):
    count = struct.unpack_from(endian + "H", tiff, offset)[0]
    entries = {}
    p = offset + 2
    for _ in range(count):
        tag, typ, n, raw = struct.unpack_from(endian + "HHI4s", tiff, p)
        p += 12
        size, _ = TYPES[typ]
        total = size * n
        if total <= 4:
            value = raw[:total]
        else:
            off = struct.unpack(endian + "I", raw)[0]
            value = tiff[off : off + total]
        entries[tag] = (typ, n, value)
    return entries


def decode(typ, n, value, endian):
    size, fmt = TYPES[typ]
    if typ == 2:
        return value.rstrip(b"\x00").decode("latin1")
    if typ == 5:
        return [a / b for a, b in (struct.unpack_from(endian + "II", value, i * 8) for i in range(n))]
    if typ in (3, 4, 9):
        return list(struct.unpack(endian + fmt * n, value[: size * n]))
    return value[:n]


def gps_decimal(vals, ref):
    dec = vals[0] + vals[1] / 60 + vals[2] / 3600
    return -dec if ref in ("S", "W") else dec


def recover_city():
    tiff = read_exif_segment(zip_member("DR_Pouce.jpg"))
    endian = ">" if tiff[:2] == b"MM" else "<"
    ifd0 = parse_ifd(tiff, struct.unpack_from(endian + "I", tiff, 4)[0], endian)
    gps_offset = decode(*ifd0[0x8825], endian)[0]
    gps = parse_ifd(tiff, gps_offset, endian)
    lat_ref = decode(*gps[1], endian)
    lat = decode(*gps[2], endian)
    lon_ref = decode(*gps[3], endian)
    lon = decode(*gps[4], endian)
    lat_dec = gps_decimal(lat, lat_ref)
    lon_dec = gps_decimal(lon, lon_ref)
    # 44.646231, -63.573287 is downtown Halifax, Nova Scotia.
    if not (44.5 < lat_dec < 44.8 and -63.8 < lon_dec < -63.4):
        raise SystemExit(f"unexpected GPS: {lat_dec}, {lon_dec}")
    return "halifax", lat_dec, lon_dec


def recover_author():
    pdf = zip_member("DR_Pouce.pdf")
    text = b""
    for stream in re.findall(rb"stream\r?\n(.*?)\r?\nendstream", pdf, re.S):
        try:
            text += zlib.decompress(stream) + b"\n"
        except zlib.error:
            pass
    m = re.search(rb"/Author<FEFF([0-9A-Fa-f]+)>", pdf)
    if not m:
        raise SystemExit("no PDF author")
    author = bytes.fromhex(m.group(1).decode()).decode("utf-16-be")
    if author != "Steve Finger":
        raise SystemExit(f"unexpected author: {author!r}")
    return author


city, lat, lon = recover_city()
author = recover_author()
answer = city + author.replace(" ", "").lower()
flag = "FLAG-" + answer
print(f"GPS={lat:.6f},{lon:.6f}")
print(f"AUTHOR={author}")
print(f"ANSWER={answer}")
print(f"FLAG={flag}")
