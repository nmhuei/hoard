#!/usr/bin/env python3
import os
from PIL import Image

ROOT = os.path.dirname(__file__)
ANALYSIS = os.path.join(ROOT, "analysis")
img = Image.open(os.path.join(ANALYSIS, "flagline_gray_norm_x4.png"))
w, h = img.size
chunks = [(0, 1500), (1200, 2700), (2400, 3900), (3600, w)]
for i, (x0, x1) in enumerate(chunks, 1):
    crop = img.crop((x0, 0, min(x1, w), h))
    path = os.path.join(ANALYSIS, f"flagline_chunk{i}.png")
    crop.save(path)
    print(path)
