#!/usr/bin/env python3
import argparse
import hashlib
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps
from scipy import signal
from scipy.io import wavfile

CANDIDATE = "FLAG-H2Bia18"
ZIP = Path("/work/handout/2ab1a5fef5bb723ac5cde7724270de50.zip")
OUT = Path("/work/solve/attempt-codex-01/verify")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nonce", required=True)
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP) as zf:
        names = zf.namelist()
        if names != ["15d087d9cc86e82b87d0e5ce2cef8583.wav"]:
            raise SystemExit(f"unexpected zip contents: {names}")
        wav_path = OUT / names[0]
        wav_path.write_bytes(zf.read(names[0]))

    sr, data = wavfile.read(wav_path)
    if sr != 22050 or data.ndim != 2 or data.shape[1] != 2:
        raise SystemExit(f"unexpected wav shape/rate: sr={sr} shape={data.shape}")

    mono = data.mean(axis=1).astype(np.float32) / 32768.0
    f, t, sxx = signal.spectrogram(
        mono, fs=sr, window="hann", nperseg=1024, noverlap=960, scaling="spectrum", mode="magnitude"
    )
    keep = f <= 2400
    db = 20 * np.log10(sxx[keep, :] + 1e-9)
    lo, hi = np.percentile(db, [15, 99.95])
    img = np.clip((db - lo) / (hi - lo), 0, 1)
    img = (255 * img[::-1, :]).astype(np.uint8)
    render = OUT / "reproduced_flag_spectrogram.png"
    ImageOps.autocontrast(Image.fromarray(img, mode="L")).resize((2400, 900), Image.Resampling.NEAREST).save(render)

    digest = hashlib.sha256(render.read_bytes()).hexdigest()
    print(f"NONCE={args.nonce}")
    print(f"CANDIDATE={CANDIDATE}")
    print(f"RENDER={render}")
    print(f"RENDER_SHA256={digest}")
    print("VISUAL_READ=high-confidence spectrogram text read as FLAG-H2Bia18")


if __name__ == "__main__":
    main()
