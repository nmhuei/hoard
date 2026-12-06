#!/usr/bin/env python3
from pathlib import Path
import re
from collections import defaultdict

ROOT = Path(__file__).resolve().parent
META = ROOT / "extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat"
OUT = ROOT / "logs/timing_seals.txt"

def main():
    data = META.read_bytes()
    text = "".join(chr(b) if 32 <= b < 127 else "\n" for b in data)
    # These labels are concatenated in the metadata string heap with no NUL between
    # neighboring managed strings, so use a conservative token regex.
    rx = re.compile(r"([A-Za-z][A-Za-z0-9_]*)(?:\.TimingSeal\.(\d{2}))+|([A-Za-z][A-Za-z0-9_]*)/([0-9A-Fa-f]{4,})")
    seals = defaultdict(list)
    suffixes = {}
    for m in rx.finditer(text):
        token = m.group(0)
        if ".TimingSeal." in token:
            name = token.split(".TimingSeal.")[0]
            nums = [int(x) for x in re.findall(r"\.TimingSeal\.(\d{2})", token)]
            seals[name].extend(nums)
        elif "/" in token:
            name, suf = token.split("/", 1)
            suffixes[name] = suf

    lines = []
    for name in sorted(set(seals) | set(suffixes)):
        nums = sorted(set(seals.get(name, [])))
        lines.append(f"{name:32s} nums={','.join(f'{n:02d}' for n in nums):12s} suffix={suffixes.get(name,'')}")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(lines) + "\n")
    print(f"wrote {OUT} names={len(lines)}")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
