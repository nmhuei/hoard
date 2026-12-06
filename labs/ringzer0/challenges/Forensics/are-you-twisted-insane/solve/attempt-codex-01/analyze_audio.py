#!/usr/bin/env python3
import math
import wave
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, filtfilt, iirnotch, spectrogram


DTMF_LOW = np.array([697, 770, 852, 941])
DTMF_HIGH = np.array([1209, 1336, 1477, 1633])
DTMF_MAP = {
    (697, 1209): "1", (697, 1336): "2", (697, 1477): "3", (697, 1633): "A",
    (770, 1209): "4", (770, 1336): "5", (770, 1477): "6", (770, 1633): "B",
    (852, 1209): "7", (852, 1336): "8", (852, 1477): "9", (852, 1633): "C",
    (941, 1209): "*", (941, 1336): "0", (941, 1477): "#", (941, 1633): "D",
}


def read_wav(path):
    rate, data = wavfile.read(path)
    if data.ndim > 1:
        data = data[:, 0]
    return rate, data.astype(np.float64)


def write_wav(path, rate, data):
    data = np.asarray(data)
    peak = max(1.0, np.max(np.abs(data)))
    out = np.int16(np.clip(data / peak * 30000, -32768, 32767))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(out.tobytes())


def bandpass(rate, data, low, high):
    b, a = butter(4, [low / (rate / 2), high / (rate / 2)], btype="band")
    return filtfilt(b, a, data)


def notch_music(rate, data):
    out = data.copy()
    for f in [120, 240, 360, 480, 600, 720, 840, 960, 1080, 1200, 1320, 1440, 1560, 1680, 1800]:
        b, a = iirnotch(f / (rate / 2), 20)
        out = filtfilt(b, a, out)
    return out


def plot_spec(path, rate, data, title):
    f, t, s = spectrogram(data, fs=rate, nperseg=512, noverlap=448, scaling="spectrum")
    db = 10 * np.log10(s + 1e-12)
    plt.figure(figsize=(14, 5))
    plt.pcolormesh(t, f, db, shading="auto", cmap="magma")
    plt.ylim(0, 4000)
    plt.xlabel("seconds")
    plt.ylabel("Hz")
    plt.title(title)
    plt.colorbar(label="dB")
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    plt.close()


def detect_dtmf(rate, data):
    win = int(rate * 0.08)
    hop = int(rate * 0.04)
    chars = []
    freqs = np.fft.rfftfreq(win, 1 / rate)
    for start in range(0, len(data) - win, hop):
        chunk = data[start:start + win] * np.hamming(win)
        spec = np.abs(np.fft.rfft(chunk))
        low_scores = [spec[np.argmin(np.abs(freqs - f))] for f in DTMF_LOW]
        high_scores = [spec[np.argmin(np.abs(freqs - f))] for f in DTMF_HIGH]
        li = int(np.argmax(low_scores))
        hi = int(np.argmax(high_scores))
        # Require both groups to dominate nearby bins enough to avoid speech false positives.
        low_f = int(DTMF_LOW[li])
        high_f = int(DTMF_HIGH[hi])
        low_score = low_scores[li]
        high_score = high_scores[hi]
        if low_score > np.median(spec) * 30 and high_score > np.median(spec) * 30:
            chars.append((start / rate, DTMF_MAP[(low_f, high_f)], low_f, high_f, float(low_score), float(high_score)))
    collapsed = []
    for row in chars:
        if not collapsed or row[1] != collapsed[-1][1] or row[0] - collapsed[-1][0] > 0.2:
            collapsed.append(row)
    return collapsed


def main():
    base = Path("solve/attempt-codex-01/work/decoded")
    out = Path("solve/attempt-codex-01/audio_analysis")
    out.mkdir(exist_ok=True)
    for wav in sorted(base.glob("*.wav")):
        rate, data = read_wav(wav)
        stem = wav.stem
        plot_spec(out / f"{stem}_spec.png", rate, data, stem)
        speech = bandpass(rate, data, 250, 3400)
        write_wav(out / f"{stem}_speechband.wav", rate, speech)
        plot_spec(out / f"{stem}_speechband_spec.png", rate, speech, stem + " speech band")
        notched = notch_music(rate, speech)
        write_wav(out / f"{stem}_notched.wav", rate, notched)
        dtmf = detect_dtmf(rate, data)
        if dtmf:
            print(f"[dtmf] {wav.name}")
            print("".join(x[1] for x in dtmf))
            for row in dtmf[:80]:
                print(" ", row[:4])
    print(f"wrote analysis to {out}")


if __name__ == "__main__":
    main()
