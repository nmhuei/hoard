#!/usr/bin/env python3
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted" / "FunnyGame_Data" / "il2cpp_data" / "Metadata" / "global-metadata.dat"
OUT = ROOT / "logs" / "encoded_usage_decode.txt"
data = META.read_bytes()

def u32(off): return struct.unpack_from("<I", data, off)[0]
def i32(off): return struct.unpack_from("<i", data, off)[0]
def cstr(off, limit=300):
    if off < 0 or off >= len(data):
        return None
    end = data.find(b"\0", off, min(len(data), off+limit))
    if end < 0:
        end = min(len(data), off+limit)
    raw = data[off:end]
    if not raw:
        return ""
    try:
        s = raw.decode("utf-8")
    except UnicodeDecodeError:
        return None
    if all(c in "\r\n\t" or 32 <= ord(c) < 127 for c in s):
        return s
    return None

pairs = [(u32(8+i*8), u32(12+i*8)) for i in range(40)]
string_off, string_size = pairs[3]  # established by existing parser
methods_off, methods_size = pairs[6]
types_off, types_size = pairs[24]

def str_by_index(idx):
    if idx < 0 or idx >= string_size:
        return None
    return cstr(string_off + idx)

def method_by_index(idx):
    off = methods_off + idx * 0x1c
    if off < methods_off or off + 0x1c > methods_off + methods_size:
        return None
    return str_by_index(i32(off))

def type_by_index(idx):
    off = types_off + idx * 0x58
    if off < types_off or off + 0x58 > types_off + types_size:
        return None
    return str_by_index(i32(off))

targets = [
    0xC004281B, 0xC004280D, 0xC0043799, 0xA000344B, 0x200100DF,
    0x2000BDD1, 0xA00000B7, 0x024526780009B76A & 0xffffffff,
]

lines = []
for val in targets:
    kind = val >> 29
    idx = val & 0x1fffffff
    lines.append(f"{val:#010x}: kind={kind} idx=0x{idx:x} dec={idx}")
    for label, fn in [
        ("string", str_by_index),
        ("method", method_by_index),
        ("type", type_by_index),
    ]:
        got = fn(idx)
        if got is not None:
            lines.append(f"  {label}: {got!r}")
    # Some IL2CPP encoded indices are byte offsets shifted or table-index shifted; try low windows.
    for adj in [idx & 0xffff, idx >> 1, idx >> 2, idx >> 3, idx >> 4]:
        got = str_by_index(adj)
        if got:
            lines.append(f"  string[{adj:#x}]: {got!r}")

OUT.write_text("\n".join(lines) + "\n")
print(OUT)
