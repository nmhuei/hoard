#!/usr/bin/env python3
import argparse
from pathlib import Path

from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("png_root", type=Path)
    ap.add_argument("out", type=Path)
    args = ap.parse_args()
    paths = sorted(args.png_root.rglob("*.png"))
    thumbs = []
    for p in paths:
        img = Image.open(p).convert("L")
        img.thumbnail((220, 160))
        tile = Image.new("RGB", (240, 195), "white")
        tile.paste(img.convert("RGB"), ((240 - img.width) // 2, 5))
        d = ImageDraw.Draw(tile)
        label = str(p.relative_to(args.png_root))[:38]
        d.text((5, 170), label, fill=(0, 0, 0))
        thumbs.append(tile)
    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 240, rows * 195), "white")
    for i, tile in enumerate(thumbs):
        sheet.paste(tile, ((i % cols) * 240, (i // cols) * 195))
    sheet.save(args.out)


if __name__ == "__main__":
    main()
