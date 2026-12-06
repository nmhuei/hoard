#!/usr/bin/env python3
from pathlib import Path
import struct, re

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat"
OUT = ROOT / "logs/custom_metadata_area.txt"

DATA = META.read_bytes()
STRING_BASE = 0x5ff54

def s_at_index(idx):
    off = STRING_BASE + idx
    end = DATA.find(b"\0", off)
    if end < 0:
        end = min(len(DATA), off + 256)
    return DATA[off:end].decode("utf-8", "replace")

def u32(off): return struct.unpack_from("<I", DATA, off)[0]
def u16(off): return struct.unpack_from("<H", DATA, off)[0]

def maybe_str(x):
    if 0 <= x < 0x200000:
        st = s_at_index(x)
        if st and all(c.isprintable() or c in "\t\n\r" for c in st[:60]):
            return st[:80]
    return ""

def main():
    lines = []
    lines.append("== Custom strings around Assembly-CSharp heap ==")
    off = 0x1ae2f9
    while off < 0x1aea00:
        end = DATA.find(b"\0", off)
        if end < 0:
            break
        raw = DATA[off:end]
        if raw:
            lines.append(f"0x{off:x} idx=0x{off-STRING_BASE:x} {raw.decode('utf-8','replace')}")
        off = end + 1

    lines.append("\n== Method records near custom methods (stride 0x1e) ==")
    start = 0x4155f4
    for i in range(0, 0x240, 0x1e):
        ro = start + i
        words = [u32(ro + j) for j in range(0, 0x18, 4)]
        tail = [u16(ro + 0x18), u16(ro + 0x1a), u16(ro + 0x1c)]
        name = maybe_str(words[0])
        extra = []
        for w in words[1:]:
            ms = maybe_str(w)
            if ms:
                extra.append(f"{w:08x}:{ms}")
        lines.append(f"0x{ro:x} rec#{i//0x1e:02d} name={name!r} words=" + " ".join(f"{w:08x}" for w in words) + " tail=" + ",".join(f"{x:04x}" for x in tail) + (" extra " + " | ".join(extra) if extra else ""))

    lines.append("\n== Type records around custom types (stride 0x4c? observed area) ==")
    for ro in range(0x74eb48, 0x750040 + 1, 0x4c):
        words = [u32(ro + j) for j in range(0, 0x40, 4)]
        name = maybe_str(words[0])
        if name:
            lines.append(f"0x{ro:x} type name={name!r} words=" + " ".join(f"{w:08x}" for w in words))

    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print("\n".join(lines[:260]))

if __name__ == "__main__":
    main()
