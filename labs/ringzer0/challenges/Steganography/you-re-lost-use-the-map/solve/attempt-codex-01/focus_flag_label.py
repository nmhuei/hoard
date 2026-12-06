#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

root = Path("/work")
img_path = root / "solve/attempt-codex-01/triage/extracted/d4c7104f4628d5d1248b82caf3546deb.jpg"
out = root / "solve/attempt-codex-01/crops"
out.mkdir(parents=True, exist_ok=True)
im = Image.open(img_path).convert("RGB")

boxes = {
    # Text-like marks just below/around the red pin.
    "under_pin_wide": (170, 1450, 620, 1780),
    "under_pin_label": (230, 1510, 600, 1685),
    "under_pin_lower": (210, 1600, 670, 1810),
    "left_pin_faint": (0, 1020, 360, 1500),
}

for name, box in boxes.items():
    base = im.crop(box)
    for i, angle in enumerate([0, -12, -18, 12, 18]):
        crop = base.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)
        crop = ImageEnhance.Contrast(crop).enhance(2.6)
        crop = ImageEnhance.Sharpness(crop).enhance(4.0)
        crop = crop.resize((crop.size[0] * 8, crop.size[1] * 8), Image.Resampling.LANCZOS)
        crop.save(out / f"flagfocus_{name}_rot{angle:+d}.png")
        gray = ImageOps.grayscale(crop)
        gray = ImageEnhance.Contrast(gray).enhance(3.0)
        gray.save(out / f"flagfocus_{name}_rot{angle:+d}_gray.png")
        print(f"{name} rot {angle}: {box}")
