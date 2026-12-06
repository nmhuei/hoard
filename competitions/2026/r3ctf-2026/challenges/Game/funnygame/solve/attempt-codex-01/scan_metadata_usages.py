#!/usr/bin/env python3
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted" / "FunnyGame_Data" / "il2cpp_data" / "Metadata" / "global-metadata.dat"
OUT = ROOT / "logs" / "metadata_usage_scan.txt"
data = META.read_bytes()

targets = [
    0xC004281B, 0xC004280D, 0xC0043799, 0xA000344B, 0x200100DF,
    0x2000BDD1, 0xA00000B7,
]

def u32(off):
    return struct.unpack_from("<I", data, off)[0]

pairs = [(u32(8+i*8), u32(12+i*8)) for i in range(40)]
lines = ["## header pairs"]
for i, (off, size) in enumerate(pairs):
    lines.append(f"{i:02d}: off=0x{off:x} size=0x{size:x} count4={size//4 if size%4==0 else '-'} count8={size//8 if size%8==0 else '-'}")

lines.append("\n## exact target hits")
for t in targets:
    pat = struct.pack("<I", t)
    hits = []
    start = 0
    while True:
        off = data.find(pat, start)
        if off < 0:
            break
        owner = [i for i,(po,ps) in enumerate(pairs) if po <= off < po+ps]
        hits.append((off, owner))
        start = off + 1
    lines.append(f"{t:#010x}: " + ", ".join(f"0x{o:x}/pair{own[0] if own else '?'}" for o,own in hits[:80]))

lines.append("\n## candidate usage-pair tables containing high-bit encoded values")
for i, (off, size) in enumerate(pairs):
    if size % 8:
        continue
    rows = []
    high = 0
    for j in range(0, size, 8):
        a, b = u32(off+j), u32(off+j+4)
        if (a >> 29) or (b >> 29):
            high += 1
            if len(rows) < 20:
                rows.append((j//8, a, b))
    if high:
        lines.append(f"pair[{i}] high_rows={high}/{size//8}")
        for idx,a,b in rows:
            lines.append(f"  row {idx}: {a:#010x} {b:#010x}")

OUT.write_text("\n".join(lines) + "\n")
print(OUT)
