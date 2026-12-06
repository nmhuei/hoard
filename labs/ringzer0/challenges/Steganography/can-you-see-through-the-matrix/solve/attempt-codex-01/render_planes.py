#!/usr/bin/env python3
import os
from PIL import Image

ROOT = os.path.dirname(__file__)
ANALYSIS = os.path.join(ROOT, "analysis")

for name in os.listdir(ANALYSIS):
    if not name.endswith(".ppm"):
        continue
    src = os.path.join(ANALYSIS, name)
    dst = os.path.join(ANALYSIS, name[:-4] + ".png")
    Image.open(src).save(dst)
    print(dst)
