#!/usr/bin/env python3
from __future__ import annotations

import argparse
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import probe_transparentblt_memory as tb

EMR_CREATEPEN = 0x26


def createpen(handle: int = 16, style: int = 0, width: int = 1, color: int = 0) -> bytes:
    body = b"".join([
        tb.u32(handle),
        tb.u32(style),
        tb.i32(width),
        tb.i32(0),
        tb.u32(color),
    ])
    return tb.record(EMR_CREATEPEN, body)


def build(width: int, delta: int) -> bytes:
    tail = f"CORR_DELTA={delta:08x};".encode() + b"R" * 96
    recs = [
        tb.transparent_blt(width, delta),
        tb.gdi_comment(b"C08CORR!" + tail),
        createpen(16),
    ]
    total = 88 + sum(map(len, recs)) + 20
    return tb.header(total, 1 + len(recs) + 1) + b"".join(recs) + tb.eof()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--width", type=int, default=128)
    ap.add_argument("--deltas", default="192,384,512,1024,12800,14336,52224,63488")
    ap.add_argument("--out", type=Path, default=Path("solve/attempt-codex-08/work/tb-tablebase-corr/probes"))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for delta in [int(x, 0) for x in args.deltas.split(",") if x.strip()]:
        name = f"tb_corr_{delta:+06d}.emf".replace("+", "p").replace("-", "m")
        path = args.out / name
        path.write_bytes(build(args.width, delta))
        print(f"wrote {path} delta={delta} bytes={path.stat().st_size}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
