#!/usr/bin/env python3
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat"
OUT = ROOT / "logs/metadata_refs.txt"

NEEDLES = [
    "Assembly-CSharp.dll", "ApproachRingAudit", "WarmChartCache", "RebuildTimingSeal",
    "judgementSeal", "VerifyJudgementSeal", "Ledger", "warmState", "Route", "Nodes",
    "ChartFalseVault", "TryOpen", "CacheLane", "ChartLongHashGate", "ChartLaneMath",
    "TimingWindowNode00", "TimingWindowNode63",
]

def main():
    data = META.read_bytes()
    string_heap = 0x5ff54
    lines = []
    for needle in NEEDLES:
        pos = data.find(needle.encode())
        if pos < 0:
            lines.append(f"{needle}: not found")
            continue
        idx = pos - string_heap
        pat = struct.pack("<i", idx)
        refs = [i for i in range(len(data)) if data.startswith(pat, i)]
        lines.append(f"{needle}: file_off=0x{pos:x} string_index=0x{idx:x} refs={','.join(hex(r) for r in refs[:50])}")
        for r in refs[:20]:
            lo = max(0, r - 64)
            hi = min(len(data), r + 128)
            words = [struct.unpack_from("<I", data, o)[0] for o in range(r - (r % 4), min(hi, r - (r % 4) + 64), 4)]
            lines.append(f"  refctx@0x{r:x}: " + " ".join(f"{w:08x}" for w in words))
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT}")
    print("\n".join(lines[:200]))

if __name__ == "__main__":
    main()
