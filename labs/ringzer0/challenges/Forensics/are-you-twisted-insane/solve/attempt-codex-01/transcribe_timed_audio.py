#!/usr/bin/env python3
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from transformers import pipeline


def crop(src, dst, start, end):
    rate, data = wavfile.read(src)
    if data.ndim > 1:
        data = data[:, 0]
    lo = max(0, int(start * rate))
    hi = min(len(data), int(end * rate))
    wavfile.write(dst, rate, data[lo:hi].astype(data.dtype))


def active_windows(src):
    rate, data = wavfile.read(src)
    if data.ndim > 1:
        data = data[:, 0]
    data = data.astype(np.float64)
    win = rate // 2
    rms = []
    for i in range(0, len(data), win):
        chunk = data[i:i + win]
        rms.append((i / rate, float(np.sqrt(np.mean(chunk * chunk))) if len(chunk) else 0.0))
    vals = np.array([x[1] for x in rms])
    threshold = max(100.0, float(np.median(vals) + np.std(vals)))
    windows = []
    in_start = None
    last = 0
    for t, r in rms:
        if r >= threshold and in_start is None:
            in_start = max(0.0, t - 1.0)
        if in_start is not None and r < threshold:
            last = t + 1.0
            if last - in_start >= 1.0:
                windows.append((in_start, last))
            in_start = None
    if in_start is not None:
        windows.append((in_start, len(data) / rate))
    # Merge close regions.
    merged = []
    for s, e in windows:
        if merged and s - merged[-1][1] < 1.0:
            merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return merged


def main():
    base = Path("solve/attempt-codex-01/timed_recon")
    out = Path("solve/attempt-codex-01/timed_recon/crops")
    out.mkdir(exist_ok=True)
    sources = [
        base / "remote_to_local_timed.wav",
        base / "both_timed.wav",
        base / "remote_ssrc_9b45bc9_timed.wav",
        base / "remote_ssrc_389b1e59_timed.wav",
    ]
    clips = []
    for src in sources:
        for i, (s, e) in enumerate(active_windows(src), 1):
            dst = out / f"{src.stem}_active{i}_{s:.1f}_{e:.1f}.wav"
            crop(src, dst, s, e)
            clips.append(dst)
        # Include known windows plus a full <=30s leading segment for comparison.
        for s, e in [(0, 8), (28, 38.5)]:
            dst = out / f"{src.stem}_manual_{s:g}_{e:g}.wav"
            crop(src, dst, s, e)
            clips.append(dst)

    asr = pipeline("automatic-speech-recognition", model="openai/whisper-small.en", device=-1)
    for clip in clips:
        print(f"--- {clip}")
        try:
            print(asr(str(clip)))
        except Exception as exc:
            print(f"ERROR {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
