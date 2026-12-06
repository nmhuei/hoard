#!/usr/bin/env python3
import base64
import re
import sys
from pathlib import Path
from urllib.parse import unquote_to_bytes


def decode_obf(s):
    try:
        raw = base64.b64decode(s + "=" * ((4 - len(s) % 4) % 4), validate=False)
        pct = "".join(f"%{b:02x}" for b in raw)
        return unquote_to_bytes(pct).decode("utf-8", "replace")
    except Exception:
        return None


def strings_from_arrays(src):
    out = []
    for m in re.finditer(r"\[(?:'[^']*'(?:,)?)+\]", src):
        arr = m.group(0)
        vals = re.findall(r"'([^']*)'", arr)
        if len(vals) >= 5:
            out.extend(vals)
    return out


def main():
    for fn in sys.argv[1:]:
        src = Path(fn).read_text(errors="ignore")
        seen = set()
        print(f"### {fn}")
        for s in strings_from_arrays(src):
            d = decode_obf(s)
            candidates = [s]
            if d and d != s:
                candidates.append(d)
            for c in candidates:
                if c in seen:
                    continue
                seen.add(c)
                if re.search(r"[A-Za-z0-9_./:-]{3,}", c) and not re.fullmatch(r"[A-Za-z0-9+/=]{20,}", c):
                    print(c)


if __name__ == "__main__":
    main()
