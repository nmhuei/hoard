#!/usr/bin/env python3
from pathlib import Path
import re, string

files = [
    Path("solve/attempt-codex-01/extracted/GameAssembly.dll"),
    Path("solve/attempt-codex-01/extracted/FunnyGame_Data/il2cpp_data/Metadata/global-metadata.dat"),
    Path("solve/attempt-codex-01/extracted/FunnyGame_Data/globalgamemanagers.assets"),
    Path("solve/attempt-codex-01/extracted/FunnyGame_Data/sharedassets0.assets"),
    Path("solve/attempt-codex-01/extracted/FunnyGame_Data/resources.assets"),
    Path("solve/attempt-codex-01/extracted/FunnyGame_Data/level0"),
]
keywords = [
    "Approach", "Chart", "Timing", "Hidden", "Cached", "Accuracy", "CRC", "flag",
    "R3CTF", "Input", "Result", "Submit", "Button", "Perfect", "Ledger", "Seal",
    "Try", "Open", "Decode", "Signature", "Salt", "Lane", "Ring", "Game",
]

def ascii_strings(b, minlen=4):
    for m in re.finditer(rb"[ -~]{%d,}" % minlen, b):
        yield m.start(), m.group().decode("latin1")

def utf16le_strings(b, minchars=4):
    # printable ASCII as UTF-16LE
    pat = rb"(?:(?:[\x20-\x7e]\x00){%d,})" % minchars
    for m in re.finditer(pat, b):
        try:
            yield m.start(), m.group().decode("utf-16le")
        except UnicodeDecodeError:
            pass

for path in files:
    if not path.exists():
        continue
    b = path.read_bytes()
    print(f"== {path} ascii keyword strings ==")
    seen = set()
    for off, s in ascii_strings(b, 4):
        if any(k.lower() in s.lower() for k in keywords):
            if s in seen:
                continue
            seen.add(s)
            print(f"0x{off:x}: {s[:240]}")
    print(f"== {path} utf16 keyword strings ==")
    seen.clear()
    for off, s in utf16le_strings(b, 4):
        if any(k.lower() in s.lower() for k in keywords):
            if s in seen:
                continue
            seen.add(s)
            print(f"0x{off:x}: {s[:240]}")
