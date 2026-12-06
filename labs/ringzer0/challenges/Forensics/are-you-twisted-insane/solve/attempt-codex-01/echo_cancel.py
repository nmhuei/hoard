#!/usr/bin/env python3
from pathlib import Path
import wave

import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate


def read(path):
    rate, data = wavfile.read(path)
    if data.ndim > 1:
        data = data[:, 0]
    return rate, data.astype(np.float64)


def write(path, rate, data):
    peak = max(1.0, float(np.max(np.abs(data))))
    out = np.int16(np.clip(data / peak * 30000, -32768, 32767))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(out.tobytes())


def best_delay(x, y, rate, max_ms=500):
    # Return delay d where y[t] best matches x[t-d].
    n = min(len(x), len(y), rate * 20)
    xs = x[:n] - np.mean(x[:n])
    ys = y[:n] - np.mean(y[:n])
    maxlag = int(rate * max_ms / 1000)
    c = correlate(ys, xs, mode="full")
    mid = len(xs) - 1
    window = c[mid - maxlag: mid + maxlag + 1]
    lag = int(np.argmax(np.abs(window)) - maxlag)
    return lag


def subtract_with_delay(target, ref, delay):
    out = target.copy()
    if delay >= 0:
        n = min(len(target) - delay, len(ref))
        a = ref[:n]
        b = target[delay:delay+n]
        scale = float(np.dot(b, a) / (np.dot(a, a) + 1e-9))
        out[delay:delay+n] = b - scale * a
    else:
        n = min(len(target), len(ref) + delay)
        a = ref[-delay:-delay+n]
        b = target[:n]
        scale = float(np.dot(b, a) / (np.dot(a, a) + 1e-9))
        out[:n] = b - scale * a
    return out, scale


def main():
    base = Path("solve/attempt-codex-01/timed_recon")
    outdir = Path("solve/attempt-codex-01/echo_cancel")
    outdir.mkdir(exist_ok=True)
    rate_r, remote = read(base / "remote_to_local_timed.wav")
    rate_l, local = read(base / "local_to_remote_timed.wav")
    assert rate_r == rate_l
    rate = rate_r
    for max_ms in [100, 250, 500, 1000, 2000]:
        delay = best_delay(local, remote, rate, max_ms=max_ms)
        cleaned, scale = subtract_with_delay(remote, local, delay)
        path = outdir / f"remote_minus_local_delay{delay}_scale{scale:.3f}.wav"
        write(path, rate, cleaned)
        print(f"max_ms={max_ms} delay={delay} samples ({delay/rate:.3f}s) scale={scale:.6f} file={path}")


if __name__ == "__main__":
    main()
