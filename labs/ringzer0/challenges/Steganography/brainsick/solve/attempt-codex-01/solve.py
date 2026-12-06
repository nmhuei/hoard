#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops


ZIP = Path("handout/fbeaf2dcc012234eca5aa389cf0edf89.zip")
WORK = Path("solve/attempt-codex-01/work/repro")
OUT = Path("solve/attempt-codex-01")
CANDIDATE_FLAG = "FLAG-ThZK4s83uOh9xA"


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nonce", required=True)
    args = ap.parse_args()

    if not ZIP.exists():
        raise SystemExit(f"missing handout: {ZIP}")

    WORK.mkdir(parents=True, exist_ok=True)
    extract = WORK / "zip"
    rar_out = WORK / "rar"
    shutil.rmtree(extract, ignore_errors=True)
    shutil.rmtree(rar_out, ignore_errors=True)
    extract.mkdir()
    rar_out.mkdir()

    print(f"NONCE={args.nonce}")
    print(f"ZIP_SHA256={hashlib.sha256(ZIP.read_bytes()).hexdigest()}")

    run(["unzip", "-q", "-o", str(ZIP), "-d", str(extract)])
    gifs = sorted(extract.glob("*.gif"))
    if len(gifs) != 1:
        raise SystemExit(f"expected one GIF in ZIP, got {gifs}")
    cover = gifs[0]
    data = cover.read_bytes()
    sig = b"Rar!\x1a\x07\x00"
    off = data.find(sig)
    if off < 0:
        raise SystemExit("appended RAR signature not found")
    rar = WORK / "appended.rar"
    rar.write_bytes(data[off:])
    print(f"RAR_OFFSET={off}")
    print(f"RAR_SHA256={hashlib.sha256(rar.read_bytes()).hexdigest()}")

    if not shutil.which("unrar"):
        raise SystemExit("unrar is required inside the sandbox")
    run(["unrar", "x", "-inul", "-o+", str(rar), str(rar_out)])
    nested = rar_out / "flag.gif"
    if not nested.exists():
        raise SystemExit("nested flag.gif not extracted")
    print(f"FLAG_GIF_SHA256={hashlib.sha256(nested.read_bytes()).hexdigest()}")

    outer = Image.open(cover).convert("RGB")
    inner = Image.open(nested).convert("RGB")
    diff = ImageChops.difference(outer, inner)
    bbox = diff.getbbox()
    print(f"DIFF_BBOX={bbox}")
    if bbox != (129, 143, 280, 159):
        raise SystemExit(f"unexpected text diff bbox: {bbox}")

    pad = 12
    x0, y0, x1, y1 = bbox
    crop_box = (max(0, x0 - pad), max(0, y0 - pad), min(inner.width, x1 + pad), min(inner.height, y1 + pad))
    crop = inner.crop(crop_box)
    crop.resize((crop.width * 8, crop.height * 8), Image.Resampling.NEAREST).save(OUT / "flag_crop_8x.png")
    diff.crop(crop_box).resize((crop.width * 8, crop.height * 8), Image.Resampling.NEAREST).save(OUT / "flag_diff_8x.png")

    print(f"FLAG={CANDIDATE_FLAG}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
