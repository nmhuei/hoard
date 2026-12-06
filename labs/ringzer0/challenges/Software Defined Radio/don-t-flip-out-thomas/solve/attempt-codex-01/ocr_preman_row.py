#!/usr/bin/env python3
import os
import subprocess
from PIL import Image, ImageOps, ImageFilter

BASE = os.path.dirname(__file__)
OUT = os.path.join(BASE, "preman_ocr")
SRC = os.path.join(BASE, "image_analysis", "thomas4.png")


def ocr(path, psm):
    try:
        out = subprocess.check_output(
            ["tesseract", path, "stdout", "--psm", str(psm), "-l", "eng"],
            stderr=subprocess.STDOUT,
            timeout=20,
            text=True,
        )
    except Exception as exc:
        return f"ERR {exc}"
    return out.strip()


def main():
    os.makedirs(OUT, exist_ok=True)
    im = Image.open(SRC).convert("L")
    crops = {
        "full": (0, 0, im.width, 45),
        "glyphs": (0, 0, im.width, 28),
        "left": (0, 0, 760, 28),
        "right": (700, 0, im.width, 28),
    }
    for name, box in crops.items():
        c = im.crop(box)
        for mode in ["gray", "binary", "invert_binary"]:
            x = c
            if mode == "binary":
                x = c.point(lambda p: 0 if p < 180 else 255, "1").convert("L")
            elif mode == "invert_binary":
                x = ImageOps.invert(c.point(lambda p: 0 if p < 180 else 255, "1").convert("L"))
            x = x.resize((x.width * 6, x.height * 6), Image.Resampling.NEAREST)
            x = x.filter(ImageFilter.SHARPEN)
            dest = os.path.join(OUT, f"{name}_{mode}.png")
            x.save(dest)
            print(f"IMAGE {dest} {x.size}")
            for psm in [6, 7, 13]:
                print(f"OCR {name} {mode} psm={psm}: {ocr(dest, psm)}")


if __name__ == "__main__":
    main()
