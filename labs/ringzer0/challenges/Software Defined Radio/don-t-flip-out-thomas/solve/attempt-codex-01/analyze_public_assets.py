#!/usr/bin/env python3
import os
import subprocess
from PIL import Image

BASE = os.path.dirname(__file__)
ASSETS = os.path.join(BASE, "public_assets")
OUT = os.path.join(BASE, "image_analysis")


def save_png(src, name):
    img = Image.open(src).convert("RGB")
    dest = os.path.join(OUT, name)
    img.save(dest)
    print(f"PNG {dest} {img.size}")
    return dest, img


def crop(img, box, name):
    dest = os.path.join(OUT, name)
    img.crop(box).save(dest)
    print(f"CROP {dest} {box}")
    return dest


def ocr(path):
    try:
        out = subprocess.check_output(
            ["tesseract", path, "stdout", "--psm", "6"],
            stderr=subprocess.STDOUT,
            timeout=20,
            text=True,
        )
    except Exception as exc:
        print(f"OCR {path}: {exc}")
        return
    print(f"OCR {path}:")
    print(out.strip())


def main():
    os.makedirs(OUT, exist_ok=True)
    for name in ["thomas4.webp", "thomas5.webp", "thomas7.webp"]:
        src = os.path.join(ASSETS, name)
        png, img = save_png(src, name.rsplit(".", 1)[0] + ".png")
        w, h = img.size
        crops = [
            (0, 0, w, min(h, 140), name.rsplit(".", 1)[0] + "_top.png"),
            (250, 60, min(w, 1785), min(h, 150), name.rsplit(".", 1)[0] + "_decoder_row.png"),
        ]
        for x1, y1, x2, y2, cname in crops:
            if x1 < w and y1 < h:
                cpath = crop(img, (x1, y1, x2, y2), cname)
                ocr(cpath)


if __name__ == "__main__":
    main()
