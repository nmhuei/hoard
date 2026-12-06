#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageChops, ImageOps

outer = Image.open("solve/attempt-codex-01/work/extract/5411333e505440020a1799da6071851b.gif").convert("RGB")
inner = Image.open("solve/attempt-codex-01/work/appended_rar/extract/flag.gif").convert("RGB")
outdir = Path("solve/attempt-codex-01")
work = Path("solve/attempt-codex-01/work/flag_read")
work.mkdir(parents=True, exist_ok=True)

diff = ImageChops.difference(outer, inner)
bbox = diff.getbbox()
print(f"diff_bbox={bbox}")
if bbox:
    pad = 12
    x0, y0, x1, y1 = bbox
    crop_box = (max(0, x0-pad), max(0, y0-pad), min(inner.width, x1+pad), min(inner.height, y1+pad))
else:
    crop_box = (120, 130, 300, 170)
print(f"crop_box={crop_box}")

crop = inner.crop(crop_box)
crop.save(work / "flag_crop.png")
crop.resize((crop.width * 8, crop.height * 8), Image.Resampling.NEAREST).save(outdir / "flag_crop_8x.png")

diff_crop = diff.crop(crop_box)
diff_gray = ImageOps.grayscale(diff_crop)
diff_mask = diff_gray.point(lambda p: 255 if p else 0)
diff_mask.resize((diff_mask.width * 8, diff_mask.height * 8), Image.Resampling.NEAREST).save(outdir / "flag_diff_mask_8x.png")

print(f"saved={outdir / 'flag_crop_8x.png'}")
print(f"saved={outdir / 'flag_diff_mask_8x.png'}")
