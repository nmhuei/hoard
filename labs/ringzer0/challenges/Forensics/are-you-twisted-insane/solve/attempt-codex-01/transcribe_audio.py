#!/usr/bin/env python3
from pathlib import Path

from scipy.io import wavfile
from transformers import pipeline


def crop(src, dst, start, end):
    rate, data = wavfile.read(src)
    if data.ndim > 1:
        data = data[:, 0]
    lo = int(start * rate)
    hi = int(end * rate)
    wavfile.write(dst, rate, data[lo:hi].astype(data.dtype))


def main():
    base = Path("solve/attempt-codex-01/audio_analysis")
    raw = Path("solve/attempt-codex-01/work/decoded/stream2_pt0_67.205.74.184_12760_to_10.0.75.166_8000_ssrc9b45bc9.wav")
    stream1 = Path("solve/attempt-codex-01/work/decoded/stream1_pt0_10.0.75.166_8000_to_67.205.74.184_12760_ssrcb76fc6f8.wav")
    mix_sub = Path("solve/attempt-codex-01/work/decoded/mix_sub.wav")
    speech = base / "stream2_pt0_67.205.74.184_12760_to_10.0.75.166_8000_ssrc9b45bc9_speechband.wav"
    notched = base / "stream2_pt0_67.205.74.184_12760_to_10.0.75.166_8000_ssrc9b45bc9_notched.wav"
    crops = Path("solve/attempt-codex-01/audio_analysis/crops")
    crops.mkdir(exist_ok=True)
    wavs = []
    for src in [raw, speech, notched, stream1, mix_sub]:
        for start, end in [(0, 6), (4, 14), (14, 24), (24, 34), (30, 35.8)]:
            dst = crops / f"{src.stem}_{start:g}_{end:g}.wav"
            crop(src, dst, start, end)
            wavs.append(dst)
    wavs.append(Path("solve/attempt-codex-01/work/decoded/stream3_pt0_67.205.74.184_12760_to_10.0.75.166_8000_ssrc389b1e59.wav"))
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-small.en", device=-1)
    for wav in wavs:
        print(f"--- {wav}")
        try:
            print(asr(str(wav)))
        except Exception as e:
            print(f"ERROR {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
