#!/usr/bin/env python3
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat"
OUT = ROOT / "logs/custom_fields.txt"
DATA = META.read_bytes()
STRING_BASE = 0x5ff54
FIELD_BASE = 0x550b62
FIELD_SIZE = 0x14

TYPES = {
    "ApproachRingAudit": (0x9c55, 4),
    "ChartFalseVault": (0x9c59, 3),
    "ChartLaneMath": (0x9c5c, 0),
    "ChartLongHashGate": (0x9c5c, 3),
    "ChartRuntimeBootstrap": (0x9c5f, 4),
    "TimingWindowNodeBase": (0x9c63, 7),
}

def i32(off): return struct.unpack_from("<i", DATA, off)[0]
def u32(off): return struct.unpack_from("<I", DATA, off)[0]
def s(idx):
    off = STRING_BASE + idx
    end = DATA.find(b"\0", off)
    return DATA[off:end].decode("utf-8", "replace")

def main():
    lines = []
    for t, (start, count) in TYPES.items():
        lines.append(f"TYPE {t} fields {start:x}+{count}")
        for idx in range(start, start+count):
            off = FIELD_BASE + idx * FIELD_SIZE
            words = [u32(off+j) for j in range(0, FIELD_SIZE, 4)]
            name = s(i32(off))
            lines.append(f"  field[{idx:x}] off=0x{off:x} name={name} words=" + " ".join(f"{w:08x}" for w in words))
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
