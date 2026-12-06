#!/usr/bin/env python3
import os
import cv2
import numpy as np

ROOT = os.path.dirname(__file__)
ANALYSIS = os.path.join(ROOT, "analysis")

img = cv2.imread(os.path.join(ANALYSIS, "trailer_destripe_invert.png"), cv2.IMREAD_GRAYSCALE)
h, w = img.shape
crop = img[h - 75:h - 5, :]

# Dark strokes are candidate letters. Use several thresholds because the carrier
# leaves uneven local contrast.
for thresh in [105, 120, 135, 150, 165]:
    mask = (crop < thresh).astype(np.uint8) * 255
    # Delete small vertical carrier remnants, then join letter strokes.
    vertical = cv2.morphologyEx(mask, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, 9)))
    no_vertical = cv2.subtract(mask, vertical)
    joined = cv2.morphologyEx(no_vertical, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)))
    joined = cv2.dilate(joined, cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)), iterations=1)
    out = cv2.resize(joined, (w * 4, joined.shape[0] * 4), interpolation=cv2.INTER_NEAREST)
    path = os.path.join(ANALYSIS, f"flagline_thresh{thresh}.png")
    cv2.imwrite(path, out)
    print(path)

# Also save a contrast-normalized grayscale crop.
norm = cv2.normalize(crop, None, 0, 255, cv2.NORM_MINMAX)
norm = cv2.resize(norm, (w * 4, norm.shape[0] * 4), interpolation=cv2.INTER_CUBIC)
path = os.path.join(ANALYSIS, "flagline_gray_norm_x4.png")
cv2.imwrite(path, norm)
print(path)
