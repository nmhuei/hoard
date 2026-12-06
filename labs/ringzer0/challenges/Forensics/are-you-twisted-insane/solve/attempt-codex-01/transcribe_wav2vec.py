#!/usr/bin/env python3
from pathlib import Path

from transformers import pipeline


def main():
    clips = [
        "solve/attempt-codex-01/echo_cancel/crops/remote_minus_local_delay-10228_scale0.002_3_10.wav",
        "solve/attempt-codex-01/echo_cancel/crops/remote_minus_local_delay-3071_scale0.001_3_10.wav",
        "solve/attempt-codex-01/timed_recon/crops/both_timed_manual_0_8.wav",
        "solve/attempt-codex-01/timed_recon/crops/remote_to_local_timed_active1_0.0_8.0.wav",
    ]
    asr = pipeline("automatic-speech-recognition", model="facebook/wav2vec2-base-960h", device=-1)
    for clip in clips:
        p = Path(clip)
        if p.exists():
            print(f"--- {p}")
            print(asr(str(p)))


if __name__ == "__main__":
    main()
