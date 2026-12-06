#!/usr/bin/env python3
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps, ImageFilter

ROOT = Path(".")
LSB = ROOT / "solve" / "attempt-codex-01" / "lsb"
OUT = ROOT / "solve" / "attempt-codex-01" / "visuals" / "isolated"
OUT.mkdir(parents=True, exist_ok=True)

def load(name):
    return (np.array(Image.open(LSB / name).convert("L")) > 127)

r2 = load("plane_r2.png")
g2 = load("plane_g2.png")
b2 = load("plane_b2.png")
r1 = load("plane_r1.png")

combos = {
    "r2": r2,
    "not_r2": ~r2,
    "r2_not_g2": r2 & ~g2,
    "r2_not_b2": r2 & ~b2,
    "r2_not_g2b2": r2 & ~(g2 | b2),
    "r2_xor_g2": r2 ^ g2,
    "r2_xor_b2": r2 ^ b2,
    "r2_and_r1": r2 & r1,
    "r2_or_r1": r2 | r1,
}

for name, mask in combos.items():
    im = Image.fromarray(mask.astype(np.uint8) * 255, "L")
    im.save(OUT / f"{name}.png")
    im.filter(ImageFilter.MaxFilter(3)).save(OUT / f"{name}_dilate.png")
    ImageOps.invert(im).save(OUT / f"{name}_invert.png")

# Crops around the large text rows, enlarged 3x with nearest neighbor.
crops = {
    "top": (0, 0, 480, 120),
    "mid1": (0, 95, 480, 220),
    "mid2": (0, 180, 480, 335),
    "bottom": (0, 315, 480, 480),
    "left": (0, 0, 240, 480),
    "right": (240, 0, 480, 480),
}
for base in ["r2", "not_r2", "r2_not_g2", "r2_not_b2", "r2_not_g2b2", "r2_xor_g2", "r2_xor_b2"]:
    im = Image.open(OUT / f"{base}.png").convert("L")
    for cname, box in crops.items():
        crop = im.crop(box).resize(((box[2]-box[0])*3, (box[3]-box[1])*3), Image.Resampling.NEAREST)
        crop.save(OUT / f"{base}_{cname}_3x.png")

print(OUT)
