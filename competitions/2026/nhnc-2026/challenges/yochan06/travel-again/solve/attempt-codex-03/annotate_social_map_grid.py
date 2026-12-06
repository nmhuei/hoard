#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw


BASE = Path(__file__).resolve().parent
SRC = BASE / "gourmetride_social_posts" / "facebook_shinsatsunai_no9_00.jpg"
OUT = BASE / "gourmetride_social_posts" / "facebook_shinsatsunai_no9_grid.jpg"


def main() -> None:
    img = Image.open(SRC).convert("RGB")
    d = ImageDraw.Draw(img)
    w, h = img.size
    for x in range(0, w + 1, 25):
        color = (255, 255, 0) if x % 100 else (255, 0, 0)
        d.line((x, 0, x, h), fill=color, width=1)
        if x % 50 == 0:
            d.text((x + 2, 2), str(x), fill=(255, 0, 0))
    for y in range(0, h + 1, 25):
        color = (255, 255, 0) if y % 100 else (255, 0, 0)
        d.line((0, y, w, y), fill=color, width=1)
        if y % 50 == 0:
            d.text((2, y + 2), str(y), fill=(255, 0, 0))
    OUT.write_bytes(b"")
    img.save(OUT, quality=95)
    print(f"saved {OUT} size={w}x{h}")


if __name__ == "__main__":
    main()
