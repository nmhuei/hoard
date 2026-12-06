#!/usr/bin/env python3
from pathlib import Path

import requests
from PIL import Image, ImageDraw

BASE = "http://challenges.ringzer0ctf.com:10327/getimage.php"
HERE = Path(__file__).resolve().parent
QUALITIES = [1, 5, 10, 25, 50, 75, 90, 100]

thumbs = []
labels = []
for img_id in range(1, 6):
    for q in QUALITIES:
        path = HERE / f"image{img_id}_q{q}.jpg"
        r = requests.get(BASE, params={"id": str(img_id), "quality": str(q)}, timeout=12)
        path.write_bytes(r.content)
        im = Image.open(path).convert("RGB")
        im.thumbnail((320, 100))
        thumbs.append(im.copy())
        labels.append(f"id={img_id} q={q}")

cell_w, cell_h = 320, 126
sheet = Image.new("RGB", (cell_w * len(QUALITIES), cell_h * 5), "white")
draw = ImageDraw.Draw(sheet)
idx = 0
for row in range(5):
    for col in range(len(QUALITIES)):
        x, y = col * cell_w, row * cell_h
        sheet.paste(thumbs[idx], (x, y + 20))
        draw.text((x + 5, y + 3), labels[idx], fill=(0, 0, 0))
        idx += 1
sheet.save(HERE / "quality_grid.png")
print(HERE / "quality_grid.png")
