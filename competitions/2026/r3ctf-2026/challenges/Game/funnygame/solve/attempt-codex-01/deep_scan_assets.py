#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
BASE = ROOT / "extracted"
OUT = ROOT / "logs/deep_scan_assets.txt"

patterns = [
    ("ascii_flag", re.compile(rb"R3CTF\{[^}\r\n\x00]{1,200}\}")),
    ("utf16_flag", re.compile("R3CTF\\{[^}\\r\\n\\x00]{1,200}\\}".encode("utf-16le"))),
    ("r3ctf", re.compile(rb"R3CTF", re.I)),
    ("source_timing", re.compile(rb"TimingWindowNodes|TimingSeal|AudioFingerprint|AttributeFlagSuffix|Approach ring timing rehearsal|window-drift|pyramid\.fbx")),
    ("urls", re.compile(rb"https?://[ -~]{4,200}")),
]

def ascii_context(data, start, end, radius=96):
    lo = max(0, start - radius)
    hi = min(len(data), end + radius)
    chunk = data[lo:hi]
    return "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)

def utf16_decode(blob):
    try:
        return blob.decode("utf-16le", "replace")
    except Exception:
        return repr(blob)

def main():
    rows = []
    for path in sorted(p for p in BASE.rglob("*") if p.is_file()):
        rel = path.relative_to(ROOT)
        data = path.read_bytes()
        for name, rx in patterns:
            for m in rx.finditer(data):
                if name == "utf16_flag":
                    ctx = utf16_decode(data[max(0, m.start()-80):min(len(data), m.end()+80)])
                else:
                    ctx = ascii_context(data, m.start(), m.end())
                rows.append(f"{name} {rel}:0x{m.start():x}: {ctx}")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(rows) + ("\n" if rows else ""))
    print(f"wrote {OUT} rows={len(rows)}")
    print("\n".join(rows[:300]))

if __name__ == "__main__":
    main()
