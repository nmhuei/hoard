#!/usr/bin/env python3
from __future__ import annotations

import argparse
import struct
from pathlib import Path

EMR_HEADER = 1
EMR_EOF = 14
EMR_EXTCREATEPEN = 95


def u32(x: int) -> bytes:
    return struct.pack("<I", x & 0xFFFFFFFF)


def record(typ: int, body: bytes) -> bytes:
    if len(body) % 4:
        body += b"\0" * ((4 - len(body) % 4) % 4)
    return u32(typ) + u32(8 + len(body)) + body


def header(total_bytes: int, n_records: int) -> bytes:
    body = b"".join([
        struct.pack("<iiii", 0, 0, 1200, 1200),
        struct.pack("<iiii", 0, 0, 120000, 120000),
        u32(0x464D4520),
        u32(0x00010000),
        u32(total_bytes),
        u32(n_records),
        struct.pack("<HH", 64, 0),
        u32(0), u32(0),
        u32(0),
        struct.pack("<ii", 1200, 1200),
        struct.pack("<ii", 100, 100),
    ])
    return record(EMR_HEADER, body)


def eof() -> bytes:
    return record(EMR_EOF, u32(0) + u32(16) + u32(20))


def extcreatepen(handle: int, pen_style: int, width: int, brush_style: int, color: int, hatch: int, entries: list[int]) -> bytes:
    body = b"".join([
        u32(handle),
        u32(0), u32(0), u32(0), u32(0),
        u32(pen_style),
        u32(width),
        u32(brush_style),
        u32(color),
        u32(hatch),
        u32(len(entries)),
        b"".join(u32(x) for x in entries),
    ])
    return record(EMR_EXTCREATEPEN, body)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--handle", type=lambda s: int(s, 0), default=16)
    ap.add_argument("--pen-style", type=lambda s: int(s, 0), default=7)
    ap.add_argument("--width", type=lambda s: int(s, 0), default=1)
    ap.add_argument("--brush-style", type=lambda s: int(s, 0), default=0)
    ap.add_argument("--color", type=lambda s: int(s, 0), default=0)
    ap.add_argument("--hatch", type=lambda s: int(s, 0), default=0)
    ap.add_argument("--entries", default="")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    entries = [int(x, 0) for x in args.entries.split(",") if x.strip()]
    recs = [extcreatepen(args.handle & 0xFFFFFFFF, args.pen_style, args.width, args.brush_style, args.color, args.hatch, entries)]
    total = 88 + sum(map(len, recs)) + 20
    blob = header(total, 1 + len(recs) + 1) + b"".join(recs) + eof()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(blob)
    print(f"wrote {args.out} bytes={len(blob)} pen_style=0x{args.pen_style:x} width=0x{args.width:x} brush_style=0x{args.brush_style:x} color=0x{args.color:x} hatch=0x{args.hatch:x} entries={len(entries)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
