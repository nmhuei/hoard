#!/usr/bin/env python3
from pathlib import Path
import struct, re

meta = Path("solve/attempt-codex-01/extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat").read_bytes()
game = Path("solve/attempt-codex-01/extracted/GameAssembly.dll").read_bytes()
STRING_BASE = 0x5ff54
FIELD_BASE = 0x550b62
FIELD_STRIDE = 0x14

def u32(b, off):
    return struct.unpack_from("<I", b, off)[0]

def s_at(idx):
    off = STRING_BASE + idx
    end = meta.find(b"\0", off)
    return meta[off:end].decode("utf-8", "replace")

print("== fields 0x9c6a..0x9c85 ==")
for fid in range(0x9c6a, 0x9c86):
    off = FIELD_BASE + (fid - 0x9c55) * FIELD_STRIDE
    words = [u32(meta, off + i) for i in range(0, FIELD_STRIDE, 4)]
    print(f"field=0x{fid:x} off=0x{off:x} name={s_at(words[0])!r} words=" + " ".join(f"{w:08x}" for w in words))

hex64 = re.compile(rb"[0-9A-F]{64}")
print("\n== 32-byte hex strings and nearby private names ==")
for m in hex64.finditer(meta):
    off = m.start()
    print(f"meta_off=0x{off:x} idx=0x{off-STRING_BASE:x} text={m.group().decode()}")

print("\n== matching 32-byte literals in GameAssembly ==")
for m in hex64.finditer(game):
    off = m.start()
    print(f"game_off=0x{off:x} va=0x{0x180001000+off:x} text={m.group().decode()}")
