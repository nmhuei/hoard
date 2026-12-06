#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageChops, ImageOps, ImageStat
import numpy as np

ROOT = Path(__file__).resolve().parent
GIF = ROOT / "recon" / "tv.gif"
OUT = ROOT / "gif_analysis"
OUT.mkdir(exist_ok=True)

im = Image.open(GIF)
frames = []
for i in range(im.n_frames):
    im.seek(i)
    frame = im.convert("RGB")
    frames.append(np.array(frame, dtype=np.uint8))
    frame.save(OUT / f"frame_{i:02d}.png")

arr = np.stack(frames).astype(np.float32)
avg = arr.mean(axis=0).astype(np.uint8)
Image.fromarray(avg).save(OUT / "average.png")

med = np.median(arr, axis=0).astype(np.uint8)
Image.fromarray(med).save(OUT / "median.png")

std = arr.std(axis=0)
std_scaled = np.clip(std / max(std.max(), 1) * 255, 0, 255).astype(np.uint8)
Image.fromarray(std_scaled).save(OUT / "std.png")

first = Image.fromarray(frames[0])
for idx in range(1, len(frames)):
    diff = ImageChops.difference(first, Image.fromarray(frames[idx]))
    diff = ImageOps.autocontrast(diff)
    diff.save(OUT / f"diff_00_{idx:02d}.png")

# LSB and palette-ish thresholds can reveal text hidden under noisy TV static.
gray = np.mean(arr, axis=3).astype(np.uint8)
for bit in range(8):
    plane = ((gray[:, :, :] >> bit) & 1).mean(axis=0)
    img = (plane * 255).astype(np.uint8)
    Image.fromarray(img, "L").save(OUT / f"gray_bit{bit}_mean.png")

# Make a compact contact sheet of all frames and summary images.
thumbs = []
for p in [OUT / f"frame_{i:02d}.png" for i in range(len(frames))] + [OUT / "average.png", OUT / "median.png", OUT / "std.png"]:
    t = Image.open(p).convert("RGB")
    t.thumbnail((164, 120))
    canvas = Image.new("RGB", (164, 138), "white")
    canvas.paste(t, (0, 0))
    thumbs.append(canvas)

cols = 4
rows = (len(thumbs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 164, rows * 138), "white")
for i, t in enumerate(thumbs):
    sheet.paste(t, ((i % cols) * 164, (i // cols) * 138))
sheet.save(OUT / "contact_sheet.png")

print(f"frames={len(frames)} size={frames[0].shape[1]}x{frames[0].shape[0]}")
print(f"wrote {OUT}")
