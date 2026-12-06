#!/usr/bin/env bash
set -euo pipefail

out="solve/attempt-codex-01/ocr_variants"
mkdir -p "$out"

if ! command -v tesseract >/dev/null 2>&1; then
  apt-get update -qq >/tmp/apt.log 2>&1
  apt-get install -y -qq tesseract-ocr >/tmp/tesseract-install.log 2>&1
fi

python3 - <<'PY'
from pathlib import Path
from PIL import Image, ImageOps, ImageFilter

root = Path(".")
srcs = {
    "r2": root / "solve/attempt-codex-01/visuals/isolated/r2.png",
    "r2_xor_g2": root / "solve/attempt-codex-01/visuals/isolated/r2_xor_g2.png",
    "r2_xor_b2": root / "solve/attempt-codex-01/visuals/isolated/r2_xor_b2.png",
    "clean": root / "solve/attempt-codex-01/visuals/clean/fg_max3_min3_black_text.png",
    "components": root / "solve/attempt-codex-01/visuals/clean/components_large_black_text.png",
}
rows = {
    "row1": (0, 0, 480, 95),
    "row2": (0, 82, 480, 185),
    "row3": (0, 165, 480, 275),
    "row4": (0, 245, 480, 370),
    "row5": (0, 335, 480, 480),
}
out = root / "solve/attempt-codex-01/ocr_variants"
for sname, path in srcs.items():
    if not path.exists():
        continue
    im = Image.open(path).convert("L")
    for rname, box in rows.items():
        crop = im.crop(box)
        variants = {
            "raw": crop,
            "inv": ImageOps.invert(crop),
            "max3": crop.filter(ImageFilter.MaxFilter(3)),
            "min3": crop.filter(ImageFilter.MinFilter(3)),
            "max3min3": crop.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)),
            "min3max3": crop.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3)),
        }
        for vname, v in variants.items():
            for scale in [3, 5, 8]:
                vv = v.resize((v.width * scale, v.height * scale), Image.Resampling.NEAREST)
                vv.save(out / f"{sname}_{rname}_{vname}_{scale}x.png")
PY

log="$out/tesseract_rows.log"
: > "$log"
for f in "$out"/*.png; do
  base="$(basename "$f" .png)"
  for psm in 7 13; do
    txt="$(tesseract "$f" stdout --psm "$psm" -c tessedit_char_whitelist='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-' 2>/dev/null | tr -d '\f\r' | sed '/^[[:space:]]*$/d' | tr '\n' ' ')"
    if [ -n "$txt" ]; then
      printf '%s psm%s: %s\n' "$base" "$psm" "$txt" | tee -a "$log"
    fi
  done
done
