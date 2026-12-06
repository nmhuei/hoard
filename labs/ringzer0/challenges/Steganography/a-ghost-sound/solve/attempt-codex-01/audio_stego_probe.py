#!/usr/bin/env python3
import json
import wave
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import signal
from scipy.io import wavfile

ROOT = Path("/work")
ATT = ROOT / "solve" / "attempt-codex-01"
IN = ATT / "out" / "unzip" / "15d087d9cc86e82b87d0e5ce2cef8583.wav"
OUT = ATT / "out" / "python_probe"
OUT.mkdir(parents=True, exist_ok=True)


def pcm_to_float(a):
    if a.dtype == np.int16:
        return a.astype(np.float32) / 32768.0
    return a.astype(np.float32)


def float_to_i16(a):
    a = np.nan_to_num(a)
    peak = np.max(np.abs(a)) or 1.0
    if peak > 1.0:
        a = a / peak
    return np.clip(a * 32767, -32768, 32767).astype(np.int16)


def save_wav(name, sr, arr):
    wavfile.write(OUT / name, sr, float_to_i16(arr))


def save_spectrogram(name, sr, arr):
    if arr.ndim == 2:
        arr = arr.mean(axis=1)
    f, t, sxx = signal.spectrogram(arr, fs=sr, nperseg=1024, noverlap=768, scaling="spectrum")
    db = 10 * np.log10(sxx + 1e-12)
    lo, hi = np.percentile(db, [5, 99.7])
    img = np.clip((db - lo) / (hi - lo), 0, 1)
    img = (255 * img[::-1, :]).astype(np.uint8)
    Image.fromarray(img, mode="L").resize((max(900, img.shape[1] * 3), 600)).save(OUT / name)


def save_waveform_image(name, arr):
    if arr.ndim == 2:
        chans = [arr[:, 0], arr[:, 1], arr.mean(axis=1)]
    else:
        chans = [arr]
    w, h = 1400, 500
    canvas = np.full((h, w), 255, dtype=np.uint8)
    for ci, ch in enumerate(chans):
        ymid = int((ci + 0.5) * h / len(chans))
        scale = int(0.42 * h / len(chans))
        xs = np.linspace(0, len(ch) - 1, w).astype(int)
        ys = np.clip((ymid - ch[xs] * scale).astype(int), 0, h - 1)
        canvas[ys, np.arange(w)] = 0
        canvas[ymid, :] = np.minimum(canvas[ymid, :], 180)
    Image.fromarray(canvas, mode="L").save(OUT / name)


def extract_lsb_text(data):
    raw = data.reshape(-1).astype(np.uint16)
    candidates = {}
    for bit in range(4):
        bits = ((raw >> bit) & 1).astype(np.uint8)
        for order_name, seq in [("forward", bits), ("reverse", bits[::-1])]:
            usable = len(seq) - (len(seq) % 8)
            by = np.packbits(seq[:usable], bitorder="little").tobytes()
            text = "".join(chr(b) if 32 <= b < 127 else "." for b in by[:4000])
            if "FLAG-" in text or "flag" in text.lower():
                candidates[f"bit{bit}_{order_name}"] = text
    return candidates


with wave.open(str(IN), "rb") as wf:
    params = {
        "channels": wf.getnchannels(),
        "sample_width": wf.getsampwidth(),
        "framerate": wf.getframerate(),
        "frames": wf.getnframes(),
        "duration": wf.getnframes() / wf.getframerate(),
    }

sr, data_i16 = wavfile.read(IN)
data = pcm_to_float(data_i16)
mono = data.mean(axis=1) if data.ndim == 2 else data
left = data[:, 0] if data.ndim == 2 else data
right = data[:, 1] if data.ndim == 2 else data
side = left - right

save_wav("mono.wav", sr, mono)
save_wav("reverse_mono.wav", sr, mono[::-1])
save_wav("left.wav", sr, left)
save_wav("right.wav", sr, right)
save_wav("side_left_minus_right.wav", sr, side)
save_wav("reverse_side.wav", sr, side[::-1])
save_wav("reverse_mono_half_rate_header.wav", sr // 2, mono[::-1])
save_wav("reverse_mono_double_rate_header.wav", sr * 2, mono[::-1])

save_spectrogram("mono_spectrogram.png", sr, mono)
save_spectrogram("reverse_mono_spectrogram.png", sr, mono[::-1])
save_spectrogram("side_spectrogram.png", sr, side)
save_waveform_image("waveform.png", data)

lsb_hits = extract_lsb_text(data_i16)

with (OUT / "summary.json").open("w") as f:
    json.dump(
        {
            "params": params,
            "dtype": str(data_i16.dtype),
            "shape": list(data_i16.shape),
            "min": int(data_i16.min()),
            "max": int(data_i16.max()),
            "rms_mono": float(np.sqrt(np.mean(mono * mono))),
            "rms_side": float(np.sqrt(np.mean(side * side))),
            "lsb_hits": lsb_hits,
            "files": sorted(p.name for p in OUT.iterdir()),
        },
        f,
        indent=2,
    )

print((OUT / "summary.json").read_text())
