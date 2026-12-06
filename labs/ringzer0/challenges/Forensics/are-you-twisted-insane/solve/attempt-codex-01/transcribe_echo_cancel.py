#!/usr/bin/env python3
from pathlib import Path

from scipy.io import wavfile
from transformers import pipeline


def crop(src, dst, start, end):
    rate, data = wavfile.read(src)
    if data.ndim > 1:
        data = data[:, 0]
    wavfile.write(dst, rate, data[int(start * rate): int(end * rate)].astype(data.dtype))


def main():
    base = Path("solve/attempt-codex-01/echo_cancel")
    crops = base / "crops"
    crops.mkdir(exist_ok=True)
    clips = []
    for src in sorted(base.glob("remote_minus_local_*.wav")):
        for s, e in [(0, 8), (3, 10), (28, 38.5)]:
            dst = crops / f"{src.stem}_{s:g}_{e:g}.wav"
            crop(src, dst, s, e)
            clips.append(dst)
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-small.en", device=-1)
    for clip in clips:
        print(f"--- {clip}")
        print(asr(str(clip)))


if __name__ == "__main__":
    main()
