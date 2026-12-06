#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw


def plane_image(im, channel, bit):
    rgba = im.convert("RGBA")
    out = Image.new("L", rgba.size)
    pix = rgba.load()
    opix = out.load()
    for y in range(rgba.height):
        for x in range(rgba.width):
            opix[x, y] = 255 if ((pix[x, y][channel] >> bit) & 1) else 0
    return out


def make_sheet(path, outdir):
    im = Image.open(path).convert("RGBA")
    thumb_w = 240
    scale = thumb_w / im.width
    thumb_h = max(1, int(im.height * scale))
    names = ["R", "G", "B", "A"]
    margin = 28
    sheet = Image.new("RGB", (thumb_w * 4, (thumb_h + margin) * 4), "white")
    draw = ImageDraw.Draw(sheet)
    summary = {"file": str(path), "size": im.size, "channels": {}}
    for c, name in enumerate(names):
        vals = [p[c] for p in im.getdata()]
        summary["channels"][name] = {
            "unique": len(set(vals)),
            "min": min(vals),
            "max": max(vals),
            "lsb_ones": sum(v & 1 for v in vals),
            "pixels": len(vals),
        }
        for bit in range(4):
            pimg = plane_image(im, c, bit).resize((thumb_w, thumb_h), Image.Resampling.NEAREST).convert("RGB")
            x = bit * thumb_w
            y = c * (thumb_h + margin) + margin
            sheet.paste(pimg, (x, y))
            draw.text((x + 4, y - 22), f"{name} bit{bit}", fill=(0, 0, 0))
    outpath = outdir / f"{path.stem}_planes_contact.png"
    sheet.save(outpath)
    return summary | {"contact": str(outpath)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="+")
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    summaries = [make_sheet(Path(p), outdir) for p in args.images]
    (outdir / "plane_contact_summary.json").write_text(json.dumps(summaries, indent=2), encoding="utf-8")
    print(json.dumps(summaries, indent=2))


if __name__ == "__main__":
    main()
