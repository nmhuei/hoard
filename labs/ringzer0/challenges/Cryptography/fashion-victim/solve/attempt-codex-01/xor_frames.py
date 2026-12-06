#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance
import numpy as np

ROOT = Path(__file__).resolve().parent
GIF = ROOT / "recon" / "tv.gif"
OUT = ROOT / "xor_frames"
OUT.mkdir(exist_ok=True)

im = Image.open(GIF)
frames = []
for i in range(im.n_frames):
    im.seek(i)
    frames.append((np.array(im.convert("L")) > 127).astype(np.uint8))
arr = np.stack(frames)

parity = np.bitwise_xor.reduce(arr, axis=0)
Image.fromarray((parity * 255).astype(np.uint8), "L").save(OUT / "xor_all.png")
ImageOps.invert(Image.fromarray((parity * 255).astype(np.uint8), "L")).save(OUT / "xor_all_invert.png")

# Pair and rolling XORs, in case the hidden image is between adjacent frames.
for i in range(arr.shape[0] - 1):
    x = np.bitwise_xor(arr[i], arr[i + 1])
    Image.fromarray((x * 255).astype(np.uint8), "L").save(OUT / f"xor_{i:02d}_{i+1:02d}.png")

sum_xor = np.zeros_like(arr[0], dtype=np.uint16)
for i in range(arr.shape[0] - 1):
    sum_xor += np.bitwise_xor(arr[i], arr[i + 1]).astype(np.uint16)
img = Image.fromarray((sum_xor / max(sum_xor.max(), 1) * 255).astype(np.uint8), "L")
img = ImageOps.autocontrast(img)
img.save(OUT / "adjacent_xor_sum.png")
ImageEnhance.Contrast(img).enhance(3).save(OUT / "adjacent_xor_sum_contrast.png")

print("wrote XOR frame products:")
for p in sorted(OUT.glob("*.png"))[:8]:
    print(p)
print("...")
print(OUT / "adjacent_xor_sum_contrast.png")
