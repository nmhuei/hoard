#!/usr/bin/env python3
import os
from PIL import Image, ImageEnhance, ImageOps

BASE = os.path.dirname(__file__)
SRC = os.path.join(BASE, "image_analysis", "thomas7.png")
OUT = os.path.join(BASE, "redaction_forensics")


def main():
    os.makedirs(OUT, exist_ok=True)
    im = Image.open(SRC).convert("RGB")
    # Region around the decoded row; identify the largest horizontal near-black component.
    search_box = (300, 80, 1600, 130)
    search = im.crop(search_box)
    mask = []
    for y in range(search.height):
        row = []
        for x in range(search.width):
            p = search.getpixel((x, y))
            row.append(max(p) < 35)
        mask.append(row)
    seen = set()
    comps = []
    for y in range(search.height):
        for x in range(search.width):
            if not mask[y][x] or (x, y) in seen:
                continue
            stack = [(x, y)]
            seen.add((x, y))
            xs = []
            ys = []
            while stack:
                cx, cy = stack.pop()
                xs.append(cx)
                ys.append(cy)
                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if 0 <= nx < search.width and 0 <= ny < search.height and mask[ny][nx] and (nx, ny) not in seen:
                        seen.add((nx, ny))
                        stack.append((nx, ny))
            comps.append((len(xs), min(xs), min(ys), max(xs) + 1, max(ys) + 1))
    comps.sort(reverse=True)
    print("components", comps[:10])
    # Use the widest/largest component and pad slightly.
    _, x1, y1, x2, y2 = comps[0]
    pad = 3
    crop_box = (
        search_box[0] + max(0, x1 - pad),
        search_box[1] + max(0, y1 - pad),
        search_box[0] + min(search.width, x2 + pad),
        search_box[1] + min(search.height, y2 + pad),
    )
    crop = im.crop(crop_box)
    crop.save(os.path.join(OUT, "redaction_crop.png"))
    pixels = list(crop.getdata())
    mins = tuple(min(p[i] for p in pixels) for i in range(3))
    maxs = tuple(max(p[i] for p in pixels) for i in range(3))
    avgs = tuple(sum(p[i] for p in pixels) / len(pixels) for i in range(3))
    unique = len(set(pixels))
    near_black = sum(1 for p in pixels if max(p) < 20)
    print(f"crop_box={crop_box} size={crop.size} unique_rgb={unique} min={mins} max={maxs} avg={avgs} near_black={near_black}/{len(pixels)}")

    # Save contrast variants. If the bar is opaque black, these remain blank except compression edges.
    gray = ImageOps.grayscale(crop)
    ImageOps.autocontrast(gray).resize((crop.width * 4, crop.height * 4), Image.Resampling.NEAREST).save(os.path.join(OUT, "redaction_autocontrast_x4.png"))
    ImageEnhance.Contrast(gray).enhance(20).resize((crop.width * 4, crop.height * 4), Image.Resampling.NEAREST).save(os.path.join(OUT, "redaction_contrast20_x4.png"))
    # Difference against a median-ish black fill to expose compression ripples only.
    diff = Image.new("L", gray.size)
    diff.putdata([min(255, abs(v - 0) * 12) for v in gray.getdata()])
    diff.resize((crop.width * 4, crop.height * 4), Image.Resampling.NEAREST).save(os.path.join(OUT, "redaction_blackdiff_x4.png"))


if __name__ == "__main__":
    main()
