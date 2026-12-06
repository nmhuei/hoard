#!/usr/bin/env python3
import itertools
import subprocess
from pathlib import Path

base = Path(__file__).resolve().parent
zip_path = base / "disk_extract" / "carved_10980400.zip"

prefixes = []
for a, x, b in itertools.product("O0", "xX", "O0"):
    prefixes.append(a + x + b)
suffixes = ["1337", "l337", "I337", "L337", "i337"]
middles = ["Kira", "kira", "KIRA"]
extra = [
    "0x0Kira", "OxOKira", "0x0Kira1337", "OxOKira1337",
    "willnotletyouseeit", "will_not_let_you_see_it", "will-not-let-you-see-it",
    "final", "final.zip", "wtf", "wtf.png", "flag", "flag.txt",
]

seen = []
for p in extra:
    if p not in seen:
        seen.append(p)
for pre in prefixes:
    for mid in middles:
        for suf in suffixes:
            for sep in ["", "_", "-", " "]:
                p = pre + sep + mid + sep + suf
                if p not in seen:
                    seen.append(p)

for p in seen:
    proc = subprocess.run(
        ["7z", "x", "-so", f"-p{p}", str(zip_path), "flag.txt"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    out = proc.stdout
    if b"Wrong password" not in out and b"ERROR" not in out and out.strip():
        print(f"PASSWORD={p}")
        print(out.decode("utf-8", "replace"))
        raise SystemExit(0)
print(f"Tried {len(seen)} passwords; no hit")
