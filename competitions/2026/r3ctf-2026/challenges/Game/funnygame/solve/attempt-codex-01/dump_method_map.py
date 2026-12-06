#!/usr/bin/env python3
from pathlib import Path
import struct

meta = Path("solve/attempt-codex-01/extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat").read_bytes()

STRING_BASE = 0x5ff54
METHOD_BASE = 0x4155f4
METHOD_STRIDE = 0x1e
TYPE_BASE = 0x74eb48
TYPE_STRIDE = 0x4c

def u32(off):
    return struct.unpack_from("<I", meta, off)[0]

def s_at(idx):
    off = STRING_BASE + idx
    if off < 0 or off >= len(meta):
        return f"<bad:{idx:x}>"
    end = meta.find(b"\0", off)
    if end < 0:
        end = min(off + 96, len(meta))
    try:
        return meta[off:end].decode("utf-8", "replace")
    except Exception:
        return repr(meta[off:end])

print("== method records 0x181cb..0x18280 ==")
for rec in range(0, 0x18280 - 0x181cb):
    off = METHOD_BASE + rec * METHOD_STRIDE
    idx = 0x181cb + rec
    if off + METHOD_STRIDE > len(meta):
        break
    name_idx = u32(off)
    words = [u32(off + i) for i in range(0, METHOD_STRIDE - 2, 4)]
    print(f"idx=0x{idx:x} rec={rec:03d} off=0x{off:x} name={s_at(name_idx)!r} words=" + " ".join(f"{w:08x}" for w in words))

print("\n== custom-ish type records ==")
for rec in range(0, 100):
    off = TYPE_BASE + rec * TYPE_STRIDE
    if off + TYPE_STRIDE > len(meta):
        break
    words = [u32(off + i) for i in range(0, TYPE_STRIDE, 4)]
    name = s_at(words[0])
    method_start = words[11]
    method_count = words[13]
    field_start = words[5]
    field_count = words[14]
    print(f"type_rec={rec:02d} off=0x{off:x} name={name!r} method_start=0x{method_start:x} method_count={method_count} field_start=0x{field_start:x} field_count={field_count}")
