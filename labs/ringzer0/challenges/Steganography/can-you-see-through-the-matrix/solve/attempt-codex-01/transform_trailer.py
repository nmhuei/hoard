#!/usr/bin/env python3
import os
from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps

ROOT = os.path.dirname(__file__)
ANALYSIS = os.path.join(ROOT, "analysis")

img = Image.open(os.path.join(ANALYSIS, "trailer_gray_w1280.png")).convert("L")
w, h = img.size

def save(name, im):
    path = os.path.join(ANALYSIS, name)
    im.save(path)
    print(path)

save("trailer_gray_w1280_invert.png", ImageOps.invert(img))
save("trailer_gray_w1280_equalize.png", ImageOps.equalize(img))
save("trailer_gray_w1280_autocontrast.png", ImageOps.autocontrast(img))

for y0, y1, label in [(0, h // 2, "top"), (h // 2, h, "bottom"), (max(0, h - 100), h, "bottom100"), (max(0, h - 60), h, "bottom60")]:
    crop = img.crop((0, y0, w, y1))
    crop = ImageOps.autocontrast(crop)
    save(f"trailer_{label}_x2.png", crop.resize((w * 2, (y1 - y0) * 2), Image.Resampling.NEAREST))
    save(f"trailer_{label}_blur_x2.png", crop.filter(ImageFilter.GaussianBlur(radius=1.2)).resize((w * 2, (y1 - y0) * 2), Image.Resampling.BICUBIC))

# Remove strong vertical stripe bias by subtracting each column's median-like mean.
pix = img.load()
col_means = []
for x in range(w):
    col_means.append(sum(pix[x, y] for y in range(h)) / h)
overall = sum(col_means) / w
data = bytearray()
for y in range(h):
    for x in range(w):
        v = int(pix[x, y] - col_means[x] + overall)
        data.append(max(0, min(255, v)))
destripe = Image.frombytes("L", (w, h), bytes(data))
save("trailer_destripe.png", ImageOps.autocontrast(destripe))
destripe_auto = ImageOps.autocontrast(destripe)
save("trailer_destripe_invert.png", ImageOps.invert(destripe_auto))
for y0, y1, label in [(max(0, h - 80), h, "bottom80"), (max(0, h - 60), h, "bottom60"), (max(0, h - 45), h, "bottom45")]:
    crop = ImageOps.invert(destripe_auto).crop((0, y0, w, y1))
    save(f"trailer_destripe_{label}_x4.png", crop.resize((w * 4, (y1 - y0) * 4), Image.Resampling.NEAREST))
    save(f"trailer_destripe_{label}_smooth_x4.png", crop.resize((w * 4, (y1 - y0) * 4), Image.Resampling.BICUBIC))

# Horizontal blur should suppress narrow barcode lines and leave wider text.
for radius in [1, 2, 4, 8, 12]:
    blurred = img.filter(ImageFilter.BoxBlur((radius, 0)))
    save(f"trailer_hblur{radius}.png", ImageOps.autocontrast(blurred))
    save(f"trailer_hblur{radius}_invert.png", ImageOps.invert(ImageOps.autocontrast(blurred)))

# Difference from horizontal blur highlights shapes not explained by vertical stripes.
for radius in [4, 8, 12]:
    blurred = img.filter(ImageFilter.BoxBlur((radius, 0)))
    diff = ImageChops.difference(img, blurred)
    save(f"trailer_diff_hblur{radius}.png", ImageOps.autocontrast(diff))
