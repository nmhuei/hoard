#!/usr/bin/env python3
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(__file__)
ANALYSIS = os.path.join(ROOT, "analysis")


def sheet(prefix):
    imgs = []
    for bit in range(8):
        path = os.path.join(ANALYSIS, f"{prefix}_bit{bit}.png")
        img = Image.open(path).convert("RGB")
        img.thumbnail((320, 225))
        canvas = Image.new("RGB", (320, 245), "white")
        canvas.paste(img, (0, 20))
        d = ImageDraw.Draw(canvas)
        d.text((6, 4), f"{prefix} bit {bit}", fill=(255, 0, 0))
        imgs.append(canvas)
    out = Image.new("RGB", (640, 980), "white")
    for idx, img in enumerate(imgs):
        out.paste(img, ((idx % 2) * 320, (idx // 2) * 245))
    dst = os.path.join(ANALYSIS, f"{prefix}_bits_contact.png")
    out.save(dst)
    print(dst)


for p in ["r", "g", "b", "a"]:
    sheet(p)
