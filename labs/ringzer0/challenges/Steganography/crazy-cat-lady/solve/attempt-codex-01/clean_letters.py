#!/usr/bin/env python3
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps

ROOT = Path(".")
IN = ROOT / "solve" / "attempt-codex-01" / "visuals" / "isolated" / "r2_xor_g2.png"
OUT = ROOT / "solve" / "attempt-codex-01" / "visuals" / "clean"
OUT.mkdir(parents=True, exist_ok=True)

im = Image.open(IN).convert("L")

# Black text becomes foreground. Use morphology to join letter strokes and erase small noise.
fg = ImageOps.invert(im)
variants = {
    "fg": fg,
    "fg_max3": fg.filter(ImageFilter.MaxFilter(3)),
    "fg_max5": fg.filter(ImageFilter.MaxFilter(5)),
    "fg_max3_min3": fg.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)),
    "fg_max5_min5": fg.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)),
}

for name, v in variants.items():
    ImageOps.invert(v).save(OUT / f"{name}_black_text.png")
    v.resize((v.width * 3, v.height * 3), Image.Resampling.NEAREST).save(OUT / f"{name}_white_text_3x.png")

# Component filtering on foreground pixels after slight dilation.
base = np.array(fg.filter(ImageFilter.MaxFilter(3))) > 127
h, w = base.shape
seen = np.zeros_like(base, dtype=bool)
keep = np.zeros_like(base, dtype=bool)

for y in range(h):
    for x in range(w):
        if not base[y, x] or seen[y, x]:
            continue
        q = deque([(y, x)])
        seen[y, x] = True
        pts = []
        while q:
            cy, cx = q.popleft()
            pts.append((cy, cx))
            for dy, dx in ((1,0),(-1,0),(0,1),(0,-1)):
                ny, nx = cy + dy, cx + dx
                if 0 <= ny < h and 0 <= nx < w and base[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    q.append((ny, nx))
        ys = [p[0] for p in pts]
        xs = [p[1] for p in pts]
        area = len(pts)
        bw = max(xs) - min(xs) + 1
        bh = max(ys) - min(ys) + 1
        if area >= 80 or bw >= 20 or bh >= 25:
            for py, px in pts:
                keep[py, px] = True

clean = Image.fromarray((~keep).astype(np.uint8) * 255, "L")
clean.save(OUT / "components_large_black_text.png")
clean.resize((w * 3, h * 3), Image.Resampling.NEAREST).save(OUT / "components_large_black_text_3x.png")

print(OUT)
