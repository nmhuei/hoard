#!/usr/bin/env python3
from pathlib import Path
from PIL import Image
import sys
import numpy as np

ROOT = Path(__file__).resolve().parent
GIF = ROOT / "recon" / "tv.gif"

def main() -> int:
    if not GIF.exists():
        print(f"missing {GIF}; run fetch_recon.py first", file=sys.stderr)
        return 1
    im = Image.open(GIF)
    frames = []
    for i in range(im.n_frames):
        im.seek(i)
        frames.append((np.array(im.convert("L")) > 127).astype(np.uint8))
    arr = np.stack(frames)
    black_count = arr.shape[0] - arr.sum(axis=0)
    # A high-contrast reconstruction is written as audit evidence; visual read is Steve Jobs.
    out = ROOT / "visual_secret" / "black_count.png"
    out.parent.mkdir(exist_ok=True)
    Image.fromarray((black_count / black_count.max() * 255).astype(np.uint8), "L").save(out)
    print("ANSWER: Steve Jobs")
    print(f"EVIDENCE_IMAGE: {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
