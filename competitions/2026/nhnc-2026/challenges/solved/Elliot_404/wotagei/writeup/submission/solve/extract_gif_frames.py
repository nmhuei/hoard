#!/usr/bin/env python3
"""Extract a sampled set of frames (+ a labeled contact sheet + 3 key frames)
from handout/wota.gif for reverse-image-search / manual OSINT.

Usage: run from anywhere inside the challenge folder tree; it resolves
`handout/wota.gif` relative to this script's location and writes output
next to itself (frames/, contact_sheet.png, key_first.png, key_mid.png,
key_last.png).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
# writeup/submission/solve/ -> challenge root is 3 levels up
ROOT = HERE.parents[2]
GIF = ROOT / "handout" / "wota.gif"
OUT = HERE / "frames"
OUT.mkdir(exist_ok=True)


def label(img, text):
    canvas = Image.new("RGB", (img.width, img.height + 22), "white")
    canvas.paste(img.convert("RGB"), (0, 0))
    draw = ImageDraw.Draw(canvas)
    draw.text((4, img.height + 4), text, fill=(0, 0, 0))
    return canvas


def main():
    gif = Image.open(GIF)
    frames = []
    idx = 0
    try:
        while True:
            frame = gif.copy().convert("RGB")
            frames.append(frame)
            idx += 1
            gif.seek(idx)
    except EOFError:
        pass

    print(f"frames={len(frames)} size={frames[0].size if frames else 'none'}")

    # Export a broad sample plus the first/last frames for manual/visual OSINT.
    wanted = sorted(set([0, 1, 2, 3, len(frames) - 1] + list(range(0, len(frames), max(1, len(frames) // 30)))))
    wanted = [i for i in wanted if 0 <= i < len(frames)]
    for i in wanted:
        frames[i].save(OUT / f"frame_{i:04d}.png")

    thumbs = [label(frames[i], f"frame {i}") for i in wanted]
    if thumbs:
        cols = 5
        rows = (len(thumbs) + cols - 1) // cols
        w, h = thumbs[0].size
        sheet = Image.new("RGB", (cols * w, rows * h), "white")
        for n, thumb in enumerate(thumbs):
            sheet.paste(thumb, ((n % cols) * w, (n // cols) * h))
        sheet.save(HERE / "contact_sheet.png")
        frames[wanted[0]].save(HERE / "key_first.png")
        frames[wanted[len(wanted) // 2]].save(HERE / "key_mid.png")
        frames[wanted[-1]].save(HERE / "key_last.png")


if __name__ == "__main__":
    main()
