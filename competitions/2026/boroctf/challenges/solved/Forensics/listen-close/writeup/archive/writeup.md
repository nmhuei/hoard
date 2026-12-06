# Listen Close · Forensics · 200 pts

> **Archive Writeup** — detailed/educational (Markdown only; no `.tex`/`.pdf`, ADR-0003).

**Flag:** `boroCTF{Sp3c^R0}`

## Challenge

> Those who listen closely can read between the lines. It is not always what is being said but the meanings behind it.

**Offline challenge** — single handout file: `chal.wav`.

## Recon

`file chal.wav` → RIFF WAVE, mono 16-bit PCM, 48000 Hz, 480000 samples (10.0 s).

The challenge flavour text ("listen closely", "read between the lines") is a classic spectrogram hint: text is *painted* into the audio's frequency domain so it is invisible to the ear but visible when you display the spectrogram (amplitude vs time × frequency).

`soxi chal.wav` (or Python `wave`/`scipy.io.wavfile`) confirms the format. There is no trailing/appended data beyond the single `fmt` + `data` RIFF chunk — no steganographic carrier outside the PCM samples.

## Vulnerability / key insight

**Spectrogram steganography** — the technique of encoding visible text (or an image) into an audio file by constructing a signal whose short-time Fourier transform (STFT) paints the desired pattern in the time-frequency plane.

The core insight: the human ear integrates frequency over time and is poor at detecting a short burst of broadband noise that "looks like" a letter in the spectrogram. A viewer, however, shows it immediately.

General workflow for any "listen close / hidden message in audio" forensics challenge:
1. Check the obvious channels first: file metadata, appended data, LSB of PCM samples, DTMF/morse tones.
2. If the flavour text says "read between the lines", **render the spectrogram** with a high-resolution STFT window.
3. Choose a narrow frequency band and a fine time resolution so individual glyphs resolve cleanly.
4. Zoom ambiguous glyphs carefully — common misreads are `0`/`O`, `3`/`E`, `^`/`A`.

## Exploitation

### Step 1 — generate the spectrogram

Using `sox` (available in the `ctftools` sandbox):

```bash
# Inside sandbox/box listen-close
sox handout/chal.wav -n spectrogram -o spec.png -x 3000 -y 1200 -z 90
```

`-x` = pixel width (time axis), `-y` = pixel height (frequency axis), `-z` = dynamic range in dB.

Equivalently, with Python/scipy inside the sandbox:

```python
import numpy as np, scipy.io.wavfile as wf, scipy.signal as sg, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rate, data = wf.read("handout/chal.wav")
f, t, Sxx = sg.spectrogram(data, fs=rate, nperseg=2048, noverlap=1792)
plt.figure(figsize=(20, 8))
plt.pcolormesh(t, f, 10*np.log10(Sxx + 1e-12), shading="gouraud", cmap="inferno")
plt.ylim(0, 10000)
plt.savefig("spec.png", dpi=150)
```

### Step 2 — read the text

The spectrogram reveals text painted in the 2–8 kHz band across the full 10-second duration:

```
boroCTF{Sp3c^R0}
```

The glyphs are rendered as broadband noise strokes against a dark background. Reading order is left-to-right.

**Ambiguous glyphs encountered and resolved:**

| Time window | Glyph | Resolution |
|---|---|---|
| 0–3.4 s | `boroCT` | unambiguous |
| 3.3–6.7 s | `F{Sp3` | opening brace drawn |
| 6.6–7.1 s | `c` | unambiguous |
| 7.15–7.9 s | `^` | symmetric inverted-V, no crossbar — caret, not `A` |
| 7.9–8.6 s | `R` | unambiguous |
| 8.6–9.3 s | `0` | clean oval — zero, not letter `O` |
| 9.3–10 s | `}` | closing brace (final glyph) |

The closing brace `}` was the hardest glyph to distinguish — at lower resolution it resembles the digit `3`. Zooming in on the 9.3–10 s segment at full resolution confirms it is a right-curly-brace shape closing the flag.

### Step 3 — verify

No other hidden channel exists in this file:
- LSB of int16 samples: pure noise, no printable runs.
- DTMF / morse tone analysis: only broadband painted noise, no pure tones.
- Chunk scan: `fmt`(16) + `data`(960000) ends exactly at EOF.

The flag is read directly from the spectrogram image.

## Flag & lesson

```
boroCTF{Sp3c^R0}
```

**Lesson:** when audio forensics flavour text says "read between the lines", render the spectrogram before anything else. The most common encoding is text painted in the 1–10 kHz band. Use high-resolution STFT parameters (large `nperseg`, high time overlap) and zoom ambiguous glyphs — `^` vs `A`, `0` vs `O`, `3` vs `E` vs `}` are the typical gotchas. Always zoom the final glyph: a closing brace can look like `3` at low resolution.
