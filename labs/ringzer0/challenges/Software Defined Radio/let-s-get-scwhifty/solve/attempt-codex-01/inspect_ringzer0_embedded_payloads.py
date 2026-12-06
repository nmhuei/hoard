#!/usr/bin/env python3
import base64
import os
import re
from collections import Counter

ROOT = os.path.dirname(__file__)
ROUTE = os.path.join(ROOT, "route_probe")
OUT = os.path.join(ROOT, "embedded_payloads")
os.makedirs(OUT, exist_ok=True)


def strings(data, min_len=5):
    out = []
    cur = bytearray()
    for b in data:
        if 32 <= b < 127:
            cur.append(b)
        else:
            if len(cur) >= min_len:
                out.append(bytes(cur).decode("latin1", "replace"))
            cur.clear()
    if len(cur) >= min_len:
        out.append(bytes(cur).decode("latin1", "replace"))
    return out


def main():
    for name in sorted(os.listdir(ROUTE)):
        path = os.path.join(ROUTE, name)
        if not (name.endswith(".html") or name.endswith(".json")):
            continue
        text = open(path, "rb").read().decode("utf-8", "replace")
        print("FILE", name, len(text))

        # Decode binary paragraphs such as the Download Center "Not authorized" message.
        for idx, m in enumerate(re.finditer(r"((?:[01]{8}\s+){8,}[01]{8})", text)):
            bits = re.findall(r"[01]{8}", m.group(1))
            decoded = bytes(int(b, 2) for b in bits)
            print("BINARY", idx, decoded.decode("utf-8", "replace")[:1000])

        # Extract embedded data images; these are site assets, but inspect for unexpected payload strings.
        for idx, m in enumerate(re.finditer(r"data:([^;]+);base64,([A-Za-z0-9+/=]+)", text)):
            mime = m.group(1)
            try:
                data = base64.b64decode(m.group(2), validate=False)
            except Exception as e:
                print("DATA_IMAGE_FAIL", idx, mime, e)
                continue
            shaish = Counter(data).most_common(5)
            out = os.path.join(OUT, f"{name[:80]}_{idx}.bin")
            with open(out, "wb") as f:
                f.write(data)
            print("DATA_IMAGE", idx, mime, len(data), data[:16], "common", shaish, "->", out)
            interesting = [s for s in strings(data) if re.search(r"FLAG|flag|sdr|challenge|Scwhifty|RingZer0|download|zip", s, re.I)]
            for s in interesting[:20]:
                print("  STR", s[:300])


if __name__ == "__main__":
    main()
