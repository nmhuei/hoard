#!/usr/bin/env python3
import audioop
import math
import struct
import wave
from pathlib import Path


def write_wav(path, pcm, rate=8000):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm)


def samples(pcm):
    return struct.unpack("<" + "h" * (len(pcm) // 2), pcm)


def rms(vals):
    if not vals:
        return 0
    return math.sqrt(sum(v * v for v in vals) / len(vals))


def zero_cross(vals):
    if len(vals) < 2:
        return 0
    return sum((a < 0) != (b < 0) for a, b in zip(vals, vals[1:])) / (len(vals) - 1)


def main():
    base = Path("rtp_payloads")
    out = Path("decoded")
    out.mkdir(exist_ok=True)
    for raw in sorted(base.glob("stream*_pt0_*.raw")):
        pcm = audioop.ulaw2lin(raw.read_bytes(), 2)
        wav = out / (raw.stem + ".wav")
        write_wav(wav, pcm)
        vals = samples(pcm)
        sec = len(vals) / 8000
        chunks = []
        for i in range(0, len(vals), 8000):
            chunk = vals[i : i + 8000]
            chunks.append((i // 8000, round(rms(chunk), 1), round(zero_cross(chunk), 4), max(chunk or [0]), min(chunk or [0])))
        print(f"{raw.name}: samples={len(vals)} seconds={sec:.2f} wav={wav} rms={rms(vals):.1f} zcr={zero_cross(vals):.4f}")
        print("  per-second sec,rms,zcr,max,min:")
        for row in chunks[:60]:
            print(" ", row)

    raws = sorted(base.glob("stream*_pt0_*.raw"))
    if len(raws) >= 2:
        pcm1 = audioop.ulaw2lin(raws[0].read_bytes(), 2)
        pcm2 = audioop.ulaw2lin(raws[1].read_bytes(), 2)
        n = min(len(pcm1), len(pcm2))
        mixes = {
            "mix_add.wav": audioop.add(pcm1[:n], pcm2[:n], 2),
            "mix_sub.wav": audioop.add(pcm1[:n], audioop.mul(pcm2[:n], 2, -1.0), 2),
            "stream1_reverse.wav": audioop.reverse(pcm1, 2),
            "stream2_reverse.wav": audioop.reverse(pcm2, 2),
        }
        for name, pcm in mixes.items():
            write_wav(out / name, pcm)
            print(f"wrote {out/name}")


if __name__ == "__main__":
    main()
