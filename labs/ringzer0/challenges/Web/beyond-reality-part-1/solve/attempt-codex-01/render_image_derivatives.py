#!/usr/bin/env python3
from pathlib import Path

from PIL import Image, ImageChops, ImageOps, ImageEnhance

HERE = Path(__file__).resolve().parent
imgs = [Image.open(HERE / f"image{i}_q100.jpg").convert("RGB") for i in range(1, 6)]

w = max(im.width for im in imgs)
h = sum(im.height for im in imgs) + 20 * (len(imgs) - 1)
sheet = Image.new("RGB", (w, h), "white")
y = 0
for im in imgs:
    sheet.paste(im, (0, y))
    y += im.height + 20
sheet.save(HERE / "contact_q100.png")

for i, im in enumerate(imgs, 1):
    gray = ImageOps.grayscale(im)
    ImageOps.autocontrast(gray).save(HERE / f"image{i}_gray_autocontrast.png")
    ImageEnhance.Contrast(gray).enhance(3.0).save(HERE / f"image{i}_gray_contrast3.png")
    for ch, name in zip(im.split(), "RGB"):
        ImageOps.autocontrast(ch).save(HERE / f"image{i}_{name}_autocontrast.png")

for a in range(len(imgs)):
    for b in range(a + 1, len(imgs)):
        d = ImageChops.difference(imgs[a], imgs[b])
        if d.getbbox():
            ImageOps.autocontrast(d).save(HERE / f"diff_{a+1}_{b+1}.png")

print("wrote contact_q100.png, channel images, and pairwise diffs")
