#!/usr/bin/env python3
from pathlib import Path

from PIL import Image

ROOT = Path(".")
SRC = ROOT / "solve" / "attempt-codex-01" / "visuals" / "clean" / "fg_max3_min3_black_text.png"
OUT = ROOT / "solve" / "attempt-codex-01" / "visuals" / "rows"
OUT.mkdir(parents=True, exist_ok=True)
im = Image.open(SRC).convert("L")

boxes = {
    "row1": (0, 0, 480, 92),
    "row2": (0, 82, 480, 180),
    "row3": (0, 165, 480, 268),
    "row4": (0, 250, 480, 365),
    "row5": (0, 340, 480, 480),
}
for name, box in boxes.items():
    crop = im.crop(box)
    crop.resize((crop.width * 5, crop.height * 5), Image.Resampling.NEAREST).save(OUT / f"{name}_5x.png")

for name, box in boxes.items():
    x0, y0, x1, y1 = box
    for i, sx in enumerate(range(0, 480, 120)):
        crop = im.crop((sx, y0, min(sx + 160, 480), y1))
        crop.resize((crop.width * 6, crop.height * 6), Image.Resampling.NEAREST).save(OUT / f"{name}_seg{i}_6x.png")

print(OUT)
