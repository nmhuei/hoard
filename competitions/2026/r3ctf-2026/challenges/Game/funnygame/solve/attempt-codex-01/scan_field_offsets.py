#!/usr/bin/env python3
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
DLL = ROOT / "extracted" / "GameAssembly.dll"
OUT = ROOT / "logs" / "field_offset_scan.txt"
data = DLL.read_bytes()

def find_seq(seq):
    pat = b"".join(struct.pack("<i", x) for x in seq)
    hits = []
    start = 0
    while True:
        off = data.find(pat, start)
        if off < 0:
            break
        hits.append(off)
        start = off + 1
    return hits

def i32(off):
    if off < 0 or off + 4 > len(data):
        return None
    return struct.unpack_from("<i", data, off)[0]

def u64(off):
    if off < 0 or off + 8 > len(data):
        return None
    return struct.unpack_from("<Q", data, off)[0]

patterns = {
    "ChartRuntimeBootstrap_candidate_28_30_40_39": [0x28, 0x30, 0x40, 0x39],
    "ChartRuntimeBootstrap_candidate_30_40_39": [0x30, 0x40, 0x39],
    "ChartLongHashGate_staticish_2f0": [0x2f0, 0x348, 0x350],
    "ChartLongHashGate_staticish_360": [0x360, 0x370, 0x37d, 0x384],
    "ChartFalseVault_core": [0x18, 0x20, 0x30],
    "FalseVault_refs": [0x40, 0x30, 0x48, 0x50, 0x58, 0x70, 0x60],
    "TimingNodeBase_refs": [0x70, 0x48],
}

lines = []
for name, seq in patterns.items():
    hits = find_seq(seq)
    lines.append(f"## {name} seq={seq} hits={len(hits)}")
    for off in hits[:32]:
        before = [i32(off - 16 + 4*j) for j in range(4)]
        after = [i32(off + 4*len(seq) + 4*j) for j in range(8)]
        lines.append(f"off=0x{off:x} before={before} after={after}")
    if len(hits) > 32:
        lines.append("... truncated")

# Also look for pointer references to any hit arrays from PE VA base 0x180000000.
all_hits = sorted({h for seq in patterns.values() for h in find_seq(seq)})
lines.append("\n## pointer references to hit arrays")
for h in all_hits[:200]:
    va = 0x180000000 + h
    pat = struct.pack("<Q", va)
    refs = []
    start = 0
    while True:
        off = data.find(pat, start)
        if off < 0:
            break
        refs.append(off)
        start = off + 1
    if refs:
        lines.append(f"array_off=0x{h:x} va=0x{va:x} refs=" + ",".join(f"0x{x:x}" for x in refs[:20]))

OUT.write_text("\n".join(lines) + "\n")
print(OUT)
