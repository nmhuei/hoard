#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps


REGIONS = {
    "round_sign": (595, 405, 695, 535),
    "blackboard": (385, 645, 485, 825),
    "small_white_sign": (392, 548, 430, 628),
    "tower_left": (0, 0, 165, 270),
    "logo_text": (0, 0, 676, 271),
}


def crop_variants(path, outdir):
    im = Image.open(path).convert("RGB")
    records = []
    for name, box in REGIONS.items():
        if box[2] > im.width or box[3] > im.height:
            continue
        crop = im.crop(box)
        scale = 8 if crop.width < 160 else 3
        big = crop.resize((crop.width * scale, crop.height * scale), Image.Resampling.LANCZOS)
        variants = {
            "raw": big,
            "gray_autocontrast": ImageOps.autocontrast(big.convert("L")).convert("RGB"),
            "sharp": ImageEnhance.Sharpness(ImageOps.autocontrast(big)).enhance(3.0),
            "edges": big.convert("L").filter(ImageFilter.FIND_EDGES).convert("RGB"),
        }
        for suffix, img in variants.items():
            out = outdir / f"{path.stem}_{name}_{suffix}.png"
            img.save(out)
            records.append({"region": name, "box": box, "variant": suffix, "file": str(out)})
    return records


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="+")
    ap.add_argument("--outdir", required=True)
    args = ap.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    records = []
    for p in args.images:
        records.extend(crop_variants(Path(p), outdir))
    (outdir / "visual_crop_probe.json").write_text(json.dumps(records, indent=2), encoding="utf-8")
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
