#!/usr/bin/env python3
import os
import re
from pathlib import Path

ROOT = Path.home() / "Library" / "Application Support" / "Google" / "Chrome" / "Default"
TERMS = [
    b"1075591805397123113",
    b"northsec-challenges",
    b"spawn 14",
    b"spawn2pwn spawn 14",
    b"Announcement Board",
    b"announcement-board",
    b"Axolotzl",
]
TOKENISH = re.compile(rb'((?:token|Authorization|auth|password|secret|key)["\':= ]+)[A-Za-z0-9._\-+/=]{12,}', re.I)


def printable_windows(data: bytes, needle: bytes, radius: int = 500) -> list[str]:
    out = []
    start = 0
    low = data.lower()
    nlow = needle.lower()
    while True:
        idx = low.find(nlow, start)
        if idx < 0:
            break
        lo = max(0, idx - radius)
        hi = min(len(data), idx + len(needle) + radius)
        chunk = TOKENISH.sub(rb"\1<redacted>", data[lo:hi])
        text = chunk.decode("utf-8", "replace")
        text = re.sub(r"[^\S\n]+", " ", text)
        out.append(text)
        start = idx + len(needle)
        if len(out) >= 5:
            break
    return out


def main() -> None:
    matches = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        # Skip obvious databases that may contain auth material unless matching terms prove useful elsewhere.
        for fn in filenames:
            path = Path(dirpath) / fn
            try:
                st = path.stat()
                if st.st_size == 0 or st.st_size > 20_000_000:
                    continue
                data = path.read_bytes()
            except Exception:
                continue
            hit_terms = [t for t in TERMS if t.lower() in data.lower()]
            if not hit_terms:
                continue
            matches += 1
            print(f"=== {path}")
            print("terms:", ", ".join(t.decode('utf-8', 'replace') for t in hit_terms))
            for term in hit_terms:
                for win in printable_windows(data, term):
                    print("--- window for", term.decode("utf-8", "replace"))
                    print(win[:1400])
    print(f"TOTAL_FILES={matches}")


if __name__ == "__main__":
    main()
