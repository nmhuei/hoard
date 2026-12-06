#!/usr/bin/env python3
from pathlib import Path

import cv2

root = Path(__file__).resolve().parents[2]
attempt = root / "solve" / "attempt-codex-01"
img = cv2.imread(str(attempt / "extracted" / "2033bb1b194adace86f99c7bb7d72e81.jpg"))
if img is None:
    raise SystemExit("image missing")

crops = {
    "top_interpret": (0, 80, img.shape[1], 280),
    "columns_1_40": (100, 90, 2200, 1900),
    "columns_10_24": (620, 350, 1220, 1750),
    "columns_15_21": (820, 350, 1160, 1750),
}
for name, (x1, y1, x2, y2) in crops.items():
    out = attempt / f"{name}.png"
    cv2.imwrite(str(out), img[y1:y2, x1:x2])
    print(out)
