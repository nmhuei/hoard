#!/usr/bin/env python3
import os
from PIL import Image, ImageEnhance

ROOT = os.path.dirname(__file__)
SRC = os.path.join(ROOT, "public_assets")
OUT = os.path.join(ROOT, "image_analysis")
os.makedirs(OUT, exist_ok=True)


def main():
    pngs = []
    for name in sorted(os.listdir(SRC)):
        if not name.lower().endswith((".webp", ".png", ".jpg", ".jpeg")):
            continue
        path = os.path.join(SRC, name)
        try:
            im = Image.open(path).convert("RGB")
        except Exception as e:
            print(f"SKIP {name}: {e}")
            continue
        base = os.path.splitext(name)[0]
        out = os.path.join(OUT, base + ".png")
        im.save(out)
        pngs.append(out)
        print(f"PNG {name} {im.size} -> {out}")
        if base.startswith("scwhifty"):
            w, h = im.size
            # Save high-contrast full and bottom/center crops; URH ASCII panes are usually lower-right/bottom.
            enh = ImageEnhance.Contrast(im).enhance(2.0)
            enh = ImageEnhance.Sharpness(enh).enhance(2.0)
            enh.resize((w * 3, h * 3)).save(os.path.join(OUT, base + "_x3.png"))
            crops = {
                "bottom": (0, int(h * 0.55), w, h),
                "center": (int(w * 0.1), int(h * 0.25), int(w * 0.95), int(h * 0.85)),
                "right": (int(w * 0.45), 0, w, h),
            }
            for cname, box in crops.items():
                c = im.crop(box)
                c = ImageEnhance.Contrast(c).enhance(2.2)
                c = ImageEnhance.Sharpness(c).enhance(2.2)
                c.resize((c.width * 4, c.height * 4)).save(os.path.join(OUT, f"{base}_{cname}_x4.png"))
    if pngs:
        thumbs = []
        for p in pngs:
            im = Image.open(p).convert("RGB")
            im.thumbnail((300, 180))
            canvas = Image.new("RGB", (320, 220), "white")
            canvas.paste(im, (10, 10))
            thumbs.append((os.path.basename(p), canvas))
        sheet = Image.new("RGB", (640, ((len(thumbs) + 1) // 2) * 220), "white")
        for i, (_, im) in enumerate(thumbs):
            sheet.paste(im, ((i % 2) * 320, (i // 2) * 220))
        sheet.save(os.path.join(OUT, "contact_sheet.png"))
        print(f"SHEET {os.path.join(OUT, 'contact_sheet.png')}")


if __name__ == "__main__":
    main()
