---
title: "Chiaroscuro — forensics"
date: "2026-05-31"
---

# Chiaroscuro · forensics · 957 pts

**Flag:** `grey{p41n73d_47_p1_0v3r_7w0}`  ("painted at pi over two" — π/2 = the FFT phase quadrant)

> **Solve provenance (read this first).** This was **solved by Codex (codex/gpt-5)**. The
> early local attempts ran the full signal-domain stego battery and a note-domain CQT/BWV846
> grid probe (`solve/bwv_grid_probe.py`) and stayed **blocked** — every branch came up "dry"
> (see `ATTEMPTS.md`). The winning insight was that the data is in the **FFT phase of the
> opening audio block**. **Post-competition (2026-05-31)** the solve was **independently
> reproduced** in this workspace via `solve/phase_stego.py`, which derives the flag from the
> WAV byte-for-byte. This writeup reflects that verified method.
>
> WARNING: An earlier version of this file described the CQT/BWV846 grid probe as the working solve
> and quoted a fabricated "Running this produces `grey{…}`" output — that script does **not**
> produce the flag and that claim was false. It has been removed.

## TL;DR

The handout is a stereo piano WAV. The flag is hidden in the **FFT phase of the first 256
samples** — not in the spectrogram, LSBs, raw samples, or audible notes (all of those return
null). The INFO title *"only the prelude was repainted"* points at the opening block. Read the
first 256 samples, split into mid `(L+R)/2` and side `L−R`, FFT each, and turn every bin's phase
into a bit by the sign of its imaginary part (inverted). Packed MSB-first: the mid channel from
bit offset 32 gives `grey{p41n73d`, the side channel from bit offset 128 gives `_47_p1_0v3r_7w0}`.

## 1. Reconnaissance

**Handout:** `handout/painted_audio.wav` — a 48 kHz stereo solo-piano render. RIFF `LIST`/`INFO`
metadata carries the riddle:

```
title = Le clair se décale vers l'obscur. Seul le prélude fut repeint.
date  = 33
genre = piano
```

The title ≈ *"The light shifts toward the dark. Only the prelude was repainted."* Two cues:
**"prélude"** -> the payload is in the **opening block** of audio; **"repeint" (repainted)** ->
the cover sound was *transformed*, not had noise added on top.

## 2. The dead-ends (what did NOT work)

Recorded honestly because they consumed the whole local effort:

- Spectrogram in every channel/band, stereo L−R subtraction, LSB and bit-plane extraction,
  echo/delay inverses, raw-bytes-as-image — all null.
- Song-ID side check: the piece Shazams as a "Clair-Obscur" / Expedition 33 OST arrangement,
  which tempts a "diff against the original" approach. A note-domain decode
  (`solve/bwv_grid_probe.py`: CQT grid vs BWV846, scanning onset/transpose/direction and reading
  per-note pitch-shift bits) was built on this idea. **It produces garbage, not the flag** — the
  song recognition was only a red-herring-ish side check, not the encoding.

## 3. The actual solve — FFT phase of the opening block

The flag name is the spoiler: `p41n73d_47_p1_0v3r_7w0` = **"painted at pi over two"** = π/2 — a
quadrant of **phase**. Magnitude spectrograms ignore phase; the data lives there.

Algorithm (`solve/phase_stego.py`):

1. Read the stereo WAV; take only the **first 256 samples**.
2. Decompose into two signals: `mid = (L + R) / 2`, `side = L − R`.
3. `np.fft.fft` over the first 256 samples of each.
4. For each FFT bin, derive one bit from the **sign of the imaginary part, inverted**:
   ```
   bit = 1 if imag(bin) <  0 else 0       # i.e. NOT(imag(bin) >= 0)
   ```
   The `>= 0` (not `> 0`) matters: bin 128 is the Nyquist bin (N=256), purely real with
   `imag == 0`, and must map to the 0 side — otherwise the side channel's leading `_` decodes to
   garbage (byte 223).
5. Pack bits **MSB-first** into ASCII bytes.
6. Read the two halves at their offsets:
   - **mid** channel from **bit offset 32** -> `grey{p41n73d` (12 bytes)
   - **side** channel from **bit offset 128** -> `_47_p1_0v3r_7w0}` (16 bytes)
7. Concatenate -> `grey{p41n73d_47_p1_0v3r_7w0}`.

Verified run output:
```
samplerate         : 48000 Hz, samples used: 256
MID  @ bit 32       : 'grey{p41n73d'
SIDE @ bit 128      : '_47_p1_0v3r_7w0}'
FLAG               : grey{p41n73d_47_p1_0v3r_7w0}
OK: derived flag matches expected byte-for-byte.
```
No flag bytes are hardcoded in the decode path; the only use of the known flag is a final
validation `assert`.

## 4. Flag & lesson

```
grey{p41n73d_47_p1_0v3r_7w0}
```

**Reusable lesson:** when audio stego survives the entire magnitude/sample/LSB battery, look at
**phase**. Phase steganography encodes bits in the sign/quadrant of FFT bins of a short block,
leaving the magnitude spectrum (and thus the spectrogram) untouched — invisible to every
visual/magnitude tool. Here the payload sat in the **opening 256-sample block** (the "prelude"),
split across the mid/side decomposition, with the flag's own text ("painted at π/2") naming the
technique. Always read the metadata riddle literally, and let the flag's plaintext hint guide the
domain. And — the lesson that prompted this rewrite — never present a non-producing script as the
solve: validate that the documented method actually emits the flag.

## Key files (`solve/`)
- `phase_stego.py` — **the verified solver** (mid/side FFT-phase decode of the first 256 samples).
- `bwv_grid_probe.py` — superseded note-domain CQT/BWV846 dead-end (does NOT produce the flag).
- `ref/wtk1-prelude1.mid` — reference MIDI used by the abandoned note-domain approach.
- handout: `handout/painted_audio.wav`.
