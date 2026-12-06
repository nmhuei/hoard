#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat"
GA = ROOT / "extracted/GameAssembly.dll"
OUT = ROOT / "logs/custom_strings.txt"

def ascii_strings(data, min_len=4):
    out = []
    cur = bytearray()
    start = 0
    for i, b in enumerate(data):
        if 32 <= b < 127:
            if not cur:
                start = i
            cur.append(b)
        else:
            if len(cur) >= min_len:
                out.append((start, cur.decode("ascii", "replace")))
            cur.clear()
    if len(cur) >= min_len:
        out.append((start, cur.decode("ascii", "replace")))
    return out

interesting = re.compile(
    r"(R3CTF|flag|Flag|Timing|Seal|Audio|Fingerprint|Window|Node|Attribute|Suffix|"
    r"Assembly-CSharp|Funny|GameManager|Player|Enemy|Score|Win|Lose|Key|Secret|"
    r"MonoBehaviour|Start|Update|Awake|OnTrigger|Collision|UnityEngine)",
)

def main():
    META.exists() or (_ for _ in ()).throw(SystemExit("metadata missing; run recon first"))
    rows = []
    for label, path in [("metadata", META), ("gameassembly", GA)]:
        data = path.read_bytes()
        for off, s in ascii_strings(data):
            if interesting.search(s):
                rows.append((label, off, s))
    rows.sort(key=lambda r: (r[0], r[1]))
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w") as f:
        for label, off, s in rows:
            f.write(f"{label}:0x{off:x}: {s}\n")
    print(f"wrote {OUT} with {len(rows)} rows")
    for label, off, s in rows[:300]:
        print(f"{label}:0x{off:x}: {s}")

if __name__ == "__main__":
    main()
