#!/usr/bin/env python3
import base64
import os
import re

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "article_placeholders")
INPUTS = [
    os.path.join(BASE, "public_assets", "article.html"),
    os.path.join(BASE, "radionugget_wayback", "snap_20250914114849_thomas"),
    os.path.join(BASE, "radionugget_wayback", "snap_20260217235057_thomas"),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    count = 0
    for src in INPUTS:
        if not os.path.exists(src):
            continue
        text = open(src, "rb").read().decode("utf-8", "replace")
        print(f"=== {src}")
        for idx, m in enumerate(re.finditer(r"data:image/([a-zA-Z0-9.+-]+);base64,([A-Za-z0-9+/=]+)", text)):
            ext = m.group(1).replace("jpeg", "jpg").split("+")[0]
            data = base64.b64decode(m.group(2))
            name = f"{os.path.basename(src)}_{idx}.{ext}"
            path = os.path.join(OUT, name)
            with open(path, "wb") as f:
                f.write(data)
            print(f"PLACEHOLDER {idx} {len(data)} bytes magic={data[:12]!r} file={path}")
            count += 1
    print(f"TOTAL {count}")


if __name__ == "__main__":
    main()
