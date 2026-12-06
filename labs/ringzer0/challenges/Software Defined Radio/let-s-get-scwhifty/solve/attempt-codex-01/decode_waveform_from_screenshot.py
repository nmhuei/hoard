#!/usr/bin/env python3
import itertools
import os
import statistics
from collections import Counter

from PIL import Image, ImageDraw

ROOT = os.path.dirname(__file__)
IMG = os.path.join(ROOT, "image_analysis", "scwhifty7.png")
OUT = os.path.join(ROOT, "waveform_decode")
os.makedirs(OUT, exist_ok=True)


def bits_to_text(bits):
    out = []
    for i in range(0, len(bits) - 7, 8):
        b = bits[i:i + 8]
        out.append(chr(int(b, 2)))
    return "".join(out)


def printable_score(s):
    good = sum(32 <= ord(c) < 127 for c in s)
    bonus = 20 if "FLAG" in s.upper() else 0
    bonus += sum(c in "FLAG-{}_abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" for c in s)
    return good * 3 + bonus


def main():
    im = Image.open(IMG).convert("RGB")
    w, h = im.size
    # URH plot area in screenshot; exclude side panels and redacted text area.
    x0, x1 = 240, 1635
    y0, y1 = 280, 330
    ys = []
    xs = []
    for x in range(x0, x1):
        dark = []
        for y in range(y0, y1):
            r, g, b = im.getpixel((x, y))
            if r < 70 and g < 70 and b < 70:
                dark.append(y)
        if dark:
            xs.append(x)
            ys.append(statistics.median(dark))
        else:
            xs.append(x)
            ys.append(None)
    # Fill gaps with nearest known value.
    last = None
    for i, y in enumerate(ys):
        if y is None:
            ys[i] = last
        else:
            last = y
    last = None
    for i in range(len(ys) - 1, -1, -1):
        if ys[i] is None:
            ys[i] = last
        else:
            last = ys[i]
    vals = [y for y in ys if y is not None]
    threshold = (min(vals) + max(vals)) / 2.0
    # Smaller y is visually higher; try both polarities below.
    raw = ["1" if y < threshold else "0" for y in ys]

    # Smooth tiny one/two-pixel glitches.
    smooth = raw[:]
    for i in range(2, len(smooth) - 2):
        window = raw[i - 2:i + 3]
        if window.count("1") >= 4:
            smooth[i] = "1"
        elif window.count("0") >= 4:
            smooth[i] = "0"

    runs = [(k, sum(1 for _ in g)) for k, g in itertools.groupby(smooth)]
    print(f"image={w}x{h} crop_x={x0}:{x1} y_range={min(vals):.1f}:{max(vals):.1f} threshold={threshold:.1f}")
    print("run_widths_common", Counter(length for _, length in runs if length >= 2).most_common(20))
    print("runs_first80", runs[:80])

    # Save trace debug overlay.
    crop = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * 2, (y1 - y0) * 6))
    crop.save(os.path.join(OUT, "trace_crop_x2y6.png"))
    dbg = im.copy()
    d = ImageDraw.Draw(dbg)
    d.rectangle((x0, y0, x1, y1), outline="red", width=2)
    d.line((x0, threshold, x1, threshold), fill="blue", width=1)
    dbg.save(os.path.join(OUT, "trace_debug.png"))

    best = []
    direct = []
    # Symbol width in screenshot pixels. Try broad range and offsets; require plausible text.
    for sym in [x / 10 for x in range(200, 601)]:  # 20.0 .. 60.0 pixels/symbol
        n = int(len(smooth) / sym)
        for off10 in range(0, int(sym * 10) or 1):
            off = off10 / 10
            sampled = []
            for i in range(n):
                center = int(round(off + (i + 0.5) * sym))
                if 0 <= center < len(smooth):
                    sampled.append(smooth[center])
            bitstr = "".join(sampled)
            for invert in [False, True]:
                b = bitstr
                if invert:
                    b = b.translate(str.maketrans("01", "10"))
                for bit_offset in range(8):
                    s = bits_to_text(b[bit_offset:])
                    score = printable_score(s)
                    if "FLAG" in s.upper() or score > 70:
                        best.append((score, sym, off, invert, bit_offset, s[:120], b[bit_offset:bit_offset + 256]))
                    if 36 <= sym <= 44 and bit_offset == 0 and off in (0, 10, 20, 30):
                        direct.append((sym, off, invert, s[:80], b[:160]))
    best.sort(reverse=True, key=lambda t: t[0])
    for row in best[:80]:
        print("CAND", row[:6], "bits", row[6])
    for row in direct[:80]:
        print("DIRECT", row)


if __name__ == "__main__":
    main()
