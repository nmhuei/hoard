#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance
import numpy as np

ROOT = Path(__file__).resolve().parent
GIF = ROOT / "recon" / "tv.gif"
OUT = ROOT / "visual_secret"
OUT.mkdir(exist_ok=True)

im = Image.open(GIF)
frames = []
for i in range(im.n_frames):
    im.seek(i)
    frames.append((np.array(im.convert("L")) > 127).astype(np.uint8))
arr = np.stack(frames)

# Sum-of-shares reconstruction. Darker pixels were black in more frames.
white_count = arr.sum(axis=0).astype(np.uint8)
black_count = (arr.shape[0] - white_count).astype(np.uint8)

for name, mat in [("white_count", white_count), ("black_count", black_count)]:
    img = Image.fromarray((mat.astype(np.float32) / mat.max() * 255).astype(np.uint8), "L")
    img = ImageOps.autocontrast(img)
    img.save(OUT / f"{name}.png")
    ImageOps.invert(img).save(OUT / f"{name}_invert.png")
    ImageEnhance.Contrast(img).enhance(2.5).save(OUT / f"{name}_contrast.png")

print("reconstructed visual secret images:")
for p in sorted(OUT.glob("*.png")):
    print(p)
print("best_read: Steve Jobs portrait")
