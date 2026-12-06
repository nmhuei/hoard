#!/usr/bin/env python3
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageEnhance, ImageOps, ImageDraw

ROOT = Path(".")
IMG = ROOT / "handout" / "6981cdaa2a3e327811985683a596c916.png"
OUT = ROOT / "solve" / "attempt-codex-01" / "visuals"
LSB = ROOT / "solve" / "attempt-codex-01" / "lsb"
OUT.mkdir(parents=True, exist_ok=True)

img = Image.open(IMG).convert("RGB")
arr = np.array(img)
h, w, _ = arr.shape

thumb_w, thumb_h = 160, 160
labels = []
planes = []
for bit in range(8):
    for cname in ["r", "g", "b", "any"]:
        p = LSB / f"plane_{cname}{bit}.png"
        if p.exists():
            labels.append(f"{cname}{bit}")
            planes.append(Image.open(p).convert("L").resize((thumb_w, thumb_h)))

sheet = Image.new("RGB", (4 * thumb_w, 8 * (thumb_h + 18)), "white")
draw = ImageDraw.Draw(sheet)
for idx, (label, plane) in enumerate(zip(labels, planes)):
    x = (idx % 4) * thumb_w
    y = (idx // 4) * (thumb_h + 18)
    sheet.paste(plane.convert("RGB"), (x, y + 18))
    draw.text((x + 4, y + 2), label, fill=(255, 0, 0))
sheet.save(OUT / "bitplane_contact.png")

# Channel difference / amplified low-order reconstructions.
channels = img.split()
for name, im in zip("rgb", channels):
    ImageOps.autocontrast(im).save(OUT / f"channel_{name}.png")

for a_name, a_idx, b_name, b_idx in [("r", 0, "g", 1), ("r", 0, "b", 2), ("g", 1, "b", 2)]:
    diff = ImageChops.difference(channels[a_idx], channels[b_idx])
    ImageOps.autocontrast(diff).save(OUT / f"diff_{a_name}{b_name}.png")

for bits in [1, 2, 3, 4]:
    low = (arr & ((1 << bits) - 1)).astype(np.uint8)
    scaled = (low * (255 // ((1 << bits) - 1))).astype(np.uint8)
    Image.fromarray(scaled, "RGB").save(OUT / f"low_{bits}_bits_rgb.png")

gray = ImageOps.grayscale(img)
ImageEnhance.Contrast(ImageOps.autocontrast(gray)).enhance(2.5).save(OUT / "gray_contrast.png")

print(OUT)
