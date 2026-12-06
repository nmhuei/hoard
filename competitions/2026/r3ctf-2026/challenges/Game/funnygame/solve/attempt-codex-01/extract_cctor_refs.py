#!/usr/bin/env python3
from pathlib import Path
import re

attempt = Path(__file__).resolve().parent
src = attempt / "logs" / "custom_disasm.txt"
out = attempt / "logs" / "cctor_refs.txt"

text = src.read_text(errors="replace").splitlines()
sections = {}
cur = None
for line in text:
    m = re.match(r"== (.+?) idx=.* va=(0x[0-9a-f]+)", line)
    if m:
        cur = m.group(1)
        sections[cur] = [line]
    elif cur:
        sections[cur].append(line)

interesting = [
    "ApproachRingAudit..cctor",
    "ChartFalseVault..cctor",
    "ChartLongHashGate..cctor",
    "ChartRuntimeBootstrap..cctor",
]

with out.open("w") as f:
    for name in interesting:
        f.write(f"\n## {name}\n")
        block = sections.get(name, [])
        for line in block:
            if (
                "lea     rcx, [rip" in line
                or "lea     rdx, [rip" in line
                or "mov     r" in line and "+ 0x" in line
                or "call    0x18033f550" in line
                or "call    0x1803ef910" in line
                or "call    0x18033ec" in line
                or "call    0x1800358d0" in line
                or "call    0x18118f8c0" in line
                or "call    0x1803449d0" in line
                or "movabs" in line
            ):
                f.write(line + "\n")

print(out)
