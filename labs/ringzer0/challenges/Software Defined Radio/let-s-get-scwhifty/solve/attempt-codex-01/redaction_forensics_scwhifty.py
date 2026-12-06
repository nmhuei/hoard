#!/usr/bin/env python3
import os
from collections import Counter

from PIL import Image, ImageChops, ImageEnhance, ImageOps

ROOT = os.path.dirname(__file__)
IMG = os.path.join(ROOT, "image_analysis", "scwhifty7.png")
OUT = os.path.join(ROOT, "redaction_forensics")
os.makedirs(OUT, exist_ok=True)


def main():
    im = Image.open(IMG).convert("RGB")
    w, h = im.size
    # Search the decoded-text pane for the large orange redaction rectangle.
    candidates = []
    for y in range(540, 610):
        run = []
        for x in range(240, 700):
            r, g, b = im.getpixel((x, y))
            if r > 180 and 45 < g < 140 and b < 30:
                run.append(x)
        if run:
            candidates.append((y, min(run), max(run), len(run)))
    print("orange_rows", candidates[:20], "...", candidates[-20:])
    if not candidates:
        print("NO_ORANGE")
        return
    y0 = min(y for y, _, _, _ in candidates)
    y1 = max(y for y, _, _, _ in candidates) + 1
    x0 = min(a for _, a, _, _ in candidates)
    x1 = max(b for _, _, b, _ in candidates) + 1
    # Expand to include edges and possible hidden antialiasing.
    box = (max(0, x0 - 20), max(0, y0 - 10), min(w, x1 + 20), min(h, y1 + 10))
    crop = im.crop(box)
    crop.save(os.path.join(OUT, "redaction_crop.png"))
    crop.resize((crop.width * 8, crop.height * 8), Image.Resampling.NEAREST).save(os.path.join(OUT, "redaction_crop_x8_nearest.png"))
    print("box", box, "size", crop.size)

    # If overlay is not perfectly flat, residuals after subtracting median color may reveal glyphs.
    pixels = list(crop.getdata())
    common = Counter(pixels).most_common(15)
    print("common_colors", common)
    bg = common[0][0]
    flat = Image.new("RGB", crop.size, bg)
    diff = ImageChops.difference(crop, flat)
    gray = ImageOps.grayscale(diff)
    for factor in [4, 12, 32, 80]:
        enh = ImageEnhance.Contrast(gray).enhance(factor)
        enh = ImageOps.autocontrast(enh)
        enh.resize((crop.width * 8, crop.height * 8), Image.Resampling.NEAREST).save(
            os.path.join(OUT, f"residual_x8_contrast_{factor}.png")
        )

    # Count dark/non-orange pixels inside the bar itself.
    inner = im.crop((x0, y0, x1, y1))
    non_orange = []
    for yy in range(inner.height):
        for xx in range(inner.width):
            r, g, b = inner.getpixel((xx, yy))
            if not (r > 180 and 45 < g < 140 and b < 30):
                non_orange.append((xx, yy, (r, g, b)))
    print("inner_non_orange_count", len(non_orange), "of", inner.width * inner.height)
    print("inner_non_orange_sample", non_orange[:80])


if __name__ == "__main__":
    main()
