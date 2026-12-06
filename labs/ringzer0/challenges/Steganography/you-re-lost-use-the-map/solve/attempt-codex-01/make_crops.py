#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter

root = Path("/work")
img_path = root / "solve/attempt-codex-01/triage/extracted/d4c7104f4628d5d1248b82caf3546deb.jpg"
out = root / "solve/attempt-codex-01/crops"
out.mkdir(parents=True, exist_ok=True)

im = Image.open(img_path).convert("RGB")
w, h = im.size
print(f"image={w}x{h}")

# Tiles are large enough for visual inspection after 3x scaling.
tile_w, tile_h = 560, 560
idx = 0
for y in range(0, h, tile_h // 2):
    for x in range(0, w, tile_w // 2):
        box = (x, y, min(x + tile_w, w), min(y + tile_h, h))
        crop = im.crop(box)
        if crop.size[0] < 200 or crop.size[1] < 200:
            continue
        # Sharpen/contrast helps read tiny map labels.
        crop = ImageEnhance.Contrast(crop).enhance(1.8)
        crop = ImageEnhance.Sharpness(crop).enhance(2.0)
        crop = crop.resize((crop.size[0] * 3, crop.size[1] * 3))
        name = f"tile_{idx:03d}_x{x}_y{y}.png"
        crop.save(out / name)
        print(name, box)
        idx += 1

# Focus around the mid/lower map where labels are sharpest.
focus_boxes = {
    "pin_area": (120, 1120, 700, 1850),
    "center_mansfield": (600, 1500, 1550, 2550),
    "bottom_rene": (1150, 2400, 2200, 3600),
    "whole_lower": (0, 1600, 2241, 3984),
}
for name, box in focus_boxes.items():
    crop = im.crop(box)
    crop = ImageEnhance.Contrast(crop).enhance(2.0)
    crop = ImageEnhance.Sharpness(crop).enhance(2.5)
    crop = crop.resize((crop.size[0] * 3, crop.size[1] * 3))
    crop.save(out / f"focus_{name}.png")
    print(f"focus_{name}.png", box)
