#!/usr/bin/env python3
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps, ImageFilter
from scipy import signal
from scipy.io import wavfile

ROOT = Path("/work")
ATT = ROOT / "solve" / "attempt-codex-01"
IN = ATT / "out" / "unzip" / "15d087d9cc86e82b87d0e5ce2cef8583.wav"
OUT = ATT / "out" / "flag_renders"
OUT.mkdir(parents=True, exist_ok=True)

sr, data = wavfile.read(IN)
mono = data.mean(axis=1).astype(np.float32) / 32768.0

for nperseg, overlap, max_freq, suffix in [
    (2048, 1900, 2600, "sharp"),
    (1024, 960, 2400, "wide"),
    (4096, 3900, 2200, "tall"),
]:
    f, t, sxx = signal.spectrogram(
        mono, fs=sr, window="hann", nperseg=nperseg, noverlap=overlap, scaling="spectrum", mode="magnitude"
    )
    keep = f <= max_freq
    db = 20 * np.log10(sxx[keep, :] + 1e-9)
    lo, hi = np.percentile(db, [15, 99.95])
    img = np.clip((db - lo) / (hi - lo), 0, 1)
    img = (255 * img[::-1, :]).astype(np.uint8)
    pil = Image.fromarray(img, mode="L")
    pil = ImageOps.autocontrast(pil)
    pil = pil.filter(ImageFilter.SHARPEN)
    pil.resize((2400, 900), Image.Resampling.NEAREST).save(OUT / f"flag_{suffix}_nearest.png")
    pil.resize((2400, 900), Image.Resampling.BICUBIC).save(OUT / f"flag_{suffix}_smooth.png")
    ImageOps.invert(pil).resize((2400, 900), Image.Resampling.NEAREST).save(OUT / f"flag_{suffix}_inverted.png")

print("wrote", sorted(p.name for p in OUT.iterdir()))
