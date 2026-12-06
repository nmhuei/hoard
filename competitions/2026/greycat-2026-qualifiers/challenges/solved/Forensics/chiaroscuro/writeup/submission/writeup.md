# Chiaroscuro  (Forensics — 957)

**Flag:** `grey{p41n73d_47_p1_0v3r_7w0}`

## 1. Solve script
- `phase_stego.py` — **the verified solver.** Loads the stereo handout WAV, takes the first 256 samples, forms mid `(L+R)/2` and side `L−R`, FFTs each, turns every bin's phase into a bit (sign of `imag`, inverted), packs MSB-first, and reads `grey{p41n73d` from the mid channel (bit offset 32) + `_47_p1_0v3r_7w0}` from the side channel (bit offset 128). Asserts the result equals the flag — runs clean, derives it byte-for-byte.
- `bwv_grid_probe.py` — **superseded dead-end** (a note-domain CQT/BWV846 grid probe). It does **not** produce the flag; kept only as a record of an exhausted approach.

## 2. TL;DR — vulnerability & solution
The data is hidden in the **FFT phase of the opening audio block**, not the spectrogram, LSBs, or samples — every signal-domain attack returns null. The WAV's INFO title ("only the **prelude** was repainted") points to the start. Take the first 256 stereo samples, split into mid `(L+R)/2` and side `L−R`, and FFT each. Each FFT bin gives one bit from the sign of its imaginary part, **inverted** (`bit = 1` when `imag < 0`, using `>= 0` so the real Nyquist bin maps to 0). Packed MSB-first: mid @ bit 32 → `grey{p41n73d`, side @ bit 128 → `_47_p1_0v3r_7w0}`.

## 3. Model & time
Solved with **Codex (GPT-5)** — ~2 hours total (the reproduction script `phase_stego.py` itself runs in ~2 minutes).

## 4. Steering / prompts (chain-of-thought)
- "Exhaust the signal domain first" — spectrogram (every channel/band), stereo L−R, LSB/bit-planes, echo/delay, raw-bytes-as-image: all dry. The data is not painted *into* the samples.
- "The metadata title IS the hint" — *"Le clair se décale vers l'obscur. Seul le prélude fut repeint"* ("light shifts to dark; only the prelude was repainted") → the payload is in the **opening block** (the "prelude"), and "repainted" hints at a transform of the existing sound, not added noise.
- "If it's not magnitude, it's phase" — normal spectrograms show magnitude; check the **phase** of the FFT of the first 256 samples instead.
- "Split mid/side" — the flag is spread across both: mid `(L+R)/2` carries `grey{p41n73d`, side `L−R` carries `_47_p1_0v3r_7w0}`.
- "Phase sign → bit, then invert" — map each bin's `imag` sign to a bit and flip the polarity; read MSB-first from bit offset 32 (mid) and 128 (side).
