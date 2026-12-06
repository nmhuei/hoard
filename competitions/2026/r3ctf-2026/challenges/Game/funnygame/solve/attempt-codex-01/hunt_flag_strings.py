#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "logs" / "flag_string_hunt.txt"
files = [
    ROOT / "extracted" / "GameAssembly.dll",
    ROOT / "extracted" / "FunnyGame_Data" / "il2cpp_data" / "Metadata" / "global-metadata.dat",
    ROOT / "extracted" / "FunnyGame_Data" / "globalgamemanagers",
    ROOT / "extracted" / "FunnyGame_Data" / "resources.assets",
]

def ascii_strings(b, minlen=4):
    for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, b):
        yield m.start(), m.group().decode("ascii", "replace")

def utf16_strings(b, minchars=4):
    # crude UTF-16LE printable sequence scanner
    pat = (rb"(?:[\x20-\x7e]\x00){" + str(minchars).encode() + rb",}")
    for m in re.finditer(pat, b):
        try:
            yield m.start(), m.group().decode("utf-16le", "replace")
        except UnicodeDecodeError:
            pass

needles = ["R3", "CTF", "flag", "Flag", "{", "Cached", "Hidden", "hidden", "success", "Success", "perfect", "Perfect"]
lines = []
for path in files:
    if not path.exists():
        continue
    b = path.read_bytes()
    lines.append(f"## {path.relative_to(ROOT)} size={len(b)}")
    hits = []
    for kind, gen in [("ascii", ascii_strings), ("utf16", utf16_strings)]:
        for off, s in gen(b):
            if any(n in s for n in needles):
                hits.append((off, kind, s[:300]))
    for off, kind, s in hits[:300]:
        lines.append(f"0x{off:x} {kind}: {s!r}")
    lines.append(f"hits={len(hits)}")

OUT.write_text("\n".join(lines) + "\n")
print(OUT)
