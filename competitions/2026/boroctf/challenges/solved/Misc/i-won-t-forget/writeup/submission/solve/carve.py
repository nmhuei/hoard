#!/usr/bin/env python3
"""
I Won't Forget — BoroCTF 2026 — Misc / 100 pts
Carve the ZIP appended after %%EOF in report.pdf, then extract REDACTED.txt.

Usage (run from the challenge root):
    python3 writeup/submission/solve/carve.py
    unzip appended.zip      # -> REDACTED.txt
"""
import zipfile
import io

PDF = "handout/report.pdf"
ZIP_OUT = "appended.zip"
ZIP_MAGIC = b"PK\x03\x04"

data = open(PDF, "rb").read()
idx = data.find(ZIP_MAGIC)
if idx == -1:
    raise SystemExit("ERROR: no ZIP magic found in PDF — check handout path")

print(f"[+] ZIP starts at byte offset {idx} (0x{idx:x})")
zip_bytes = data[idx:]
open(ZIP_OUT, "wb").write(zip_bytes)
print(f"[+] Written {len(zip_bytes)} bytes to {ZIP_OUT}")

# Extract and print REDACTED.txt directly
with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
    for name in zf.namelist():
        print(f"[+] ZIP member: {name}")
        content = zf.read(name).decode("utf-8", errors="replace")
        print("--- content ---")
        print(content)
        print("--- end ---")

print()
print("[*] Lore deduction:")
print("    Callsigns Undertaker/Wehrwolf/Laughing Fox/Snow Witch/Gunslinger")
print("    = Spearhead Squadron, 86 -Eighty-Six-")
print("    Author = Primary Handler (First District Command) = Vladilena Milize")
print("    Flag (with accent + caps): boroCTF{Vladilena_Milizé}")
