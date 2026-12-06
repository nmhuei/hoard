import itertools
import math
import re
from pathlib import Path

import librosa
import numpy as np
import pretty_midi
from scipy.io import wavfile


ROOT = Path(__file__).resolve().parents[1]
WAV = ROOT / "handout" / "painted_audio.wav"
MIDI = ROOT / "solve" / "ref" / "wtk1-prelude1.mid"


def load_audio():
    sr, data = wavfile.read(WAV)
    y = data.astype(np.float32)
    if y.ndim == 2:
        y = y.mean(axis=1)
    y /= np.max(np.abs(y)) + 1e-12
    return sr, y


def midi_events():
    pm = pretty_midi.PrettyMIDI(str(MIDI))
    notes = []
    for inst in pm.instruments:
        for n in inst.notes:
            notes.append((round(n.start, 6), n.pitch))
    notes.sort()
    # The reference is monophonic arpeggiation at the event level, but keep this
    # robust if a note-on time contains a doubled pitch.
    events = []
    for t, group in itertools.groupby(notes, key=lambda x: x[0]):
        pitches = sorted({p for _, p in group})
        events.append(pitches[-1])
    return events


def bits_to_text(bits, lsb=False):
    out = bytearray()
    for i in range(0, len(bits) - 7, 8):
        chunk = bits[i : i + 8]
        if lsb:
            val = sum((b & 1) << j for j, b in enumerate(chunk))
        else:
            val = 0
            for b in chunk:
                val = (val << 1) | (b & 1)
        out.append(val)
    return bytes(out)


def text_score(raw):
    printable = sum(32 <= b <= 126 or b in (9, 10, 13) for b in raw)
    s = raw.decode("latin1", "replace")
    bonus = 0
    if "grey{" in s:
        bonus += 100
    if re.search(r"grey\{[ -~]*\}", s):
        bonus += 200
    bonus += sum(chr(b).isalnum() or chr(b) in "{}_-" for b in raw if 32 <= b <= 126)
    return printable + bonus


def energy_probe(C, times, sr, hop, fmin_midi, pitch, radius=1):
    frame = np.clip(np.rint(times * sr / hop).astype(int), 0, C.shape[1] - 1)
    idx = np.rint((pitch - fmin_midi) * 3).astype(int)
    idx = np.clip(idx, radius, C.shape[0] - radius - 1)
    vals = C[idx, frame]
    for off in range(1, radius + 1):
        vals = np.maximum(vals, C[idx - off, frame])
        vals = np.maximum(vals, C[idx + off, frame])
    return vals


def main():
    sr, y = load_audio()
    dur = len(y) / sr
    tuning = librosa.estimate_tuning(y=y, sr=sr)
    print(f"audio_dur={dur:.6f}s tuning={tuning:+.3f} semitone")

    hop = 128
    fmin_midi = 24  # C1
    C = np.abs(
        librosa.cqt(
            y=y,
            sr=sr,
            hop_length=hop,
            fmin=librosa.midi_to_hz(fmin_midi),
            n_bins=7 * 12 * 3,
            bins_per_octave=36,
            tuning=tuning,
        )
    )
    C = np.log1p(C)
    # Emphasize note changes over sustained pedal/harmonics.
    Cdiff = np.maximum(0, C - np.pad(C[:, :-1], ((0, 0), (1, 0)), mode="edge"))

    ref = midi_events()
    n = 176
    # Search close to the observed 176-event grid, but allow a few frames of slack.
    steps = np.linspace(0.0420, 0.04255, 12)
    starts = np.linspace(0.012, 0.034, 12)
    rows = []
    # The reported lead is specifically "standard 11 bars from the prelude";
    # include src=0 densely and sample later windows only to catch a section slip.
    srcs = sorted(set([0, 1, 2, 3, 4, 8, 16, 24, 32] + list(range(0, min(len(ref) - n + 1, 260), 16))))
    for src in srcs:
        refwin = np.array(ref[src : src + n])
        for transpose in range(-24, 25):
            base_pitch = refwin + transpose
            if np.any(base_pitch < fmin_midi + 2) or np.any(base_pitch > fmin_midi + 7 * 12 - 2):
                continue
            for dark_dir in (-1, 1):
                dark_pitch = base_pitch + dark_dir
                for step in steps:
                    for start in starts:
                        times = start + np.arange(n) * step
                        if times[-1] > dur:
                            continue
                        e_base = energy_probe(Cdiff, times, sr, hop, fmin_midi, base_pitch)
                        e_dark = energy_probe(Cdiff, times, sr, hop, fmin_midi, dark_pitch)
                        margin = e_dark - e_base
                        # Normalize confidence by total local energy so loud bass attacks do not dominate.
                        denom = e_dark + e_base + 1e-9
                        conf = float(np.mean(np.abs(margin) / denom))
                        bits = (margin > 0).astype(int).tolist()
                        for seq_name, seq in (("fwd", bits), ("rev", list(reversed(bits)))):
                            for inv in (0, 1):
                                seq2 = [b ^ inv for b in seq]
                                for lsb in (False, True):
                                    raw = bits_to_text(seq2, lsb=lsb)
                                    score = text_score(raw)
                                    if score >= 25:
                                        rows.append(
                                            (
                                                score,
                                                conf,
                                                src,
                                                transpose,
                                                dark_dir,
                                                start,
                                                step,
                                                seq_name,
                                                inv,
                                                "lsb" if lsb else "msb",
                                                raw,
                                            )
                                        )
    rows.sort(reverse=True, key=lambda r: (r[0], r[1]))
    print(f"tested_rows={len(rows)}")
    for row in rows[:80]:
        score, conf, src, tr, dark_dir, start, step, seq_name, inv, order, raw = row
        text = raw.decode("latin1", "replace")
        print(
            f"score={score:3d} conf={conf:.3f} src={src:03d} tr={tr:+d} "
            f"dark={dark_dir:+d} start={start:.4f} step={step:.5f} {seq_name} inv={inv} {order} {text!r}"
        )


if __name__ == "__main__":
    main()
