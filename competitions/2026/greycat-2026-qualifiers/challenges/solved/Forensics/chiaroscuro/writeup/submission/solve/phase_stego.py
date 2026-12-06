#!/usr/bin/env python3
"""
Chiaroscuro (Grey Cat 2026, forensics / audio steganography) -- solver.

The flag is hidden in the FFT PHASE of the OPENING audio block of a stereo WAV,
NOT in the spectrogram, LSBs, or raw samples.

WAV metadata clue (LIST/INFO chunk):
    INAM = "Le clair se decale vers l'obscur. Seul le prelude fut repeint."
         = "light shifts toward dark; only the prelude was repainted"
           -> the data lives at the very START of the audio (the "prelude").
    ICRD = 33   (a nudge: 32/33-ish bit offsets are in play)
    IGNR = piano

Method:
  1. Read the stereo int16 WAV. Take ONLY the first N=256 samples.
  2. Mid/side decompose:  mid = (L + R) / 2 ,  side = L - R.
  3. FFT each (np.fft.fft) over those 256 samples.
  4. Phase -> bit by the sign of the imaginary part of each bin, then INVERT:
        bit = 0 if imag(bin) >= 0 else 1     (raw)
        bit = NOT(bit)                        (the text is in the opposite polarity)
     Equivalently bit = NOT(angle(bin) >= 0). The ">=" (not ">") matters because
     bin 128 is the Nyquist bin -- purely real with imag exactly 0 -- and must
     map to the 0 side so the SIDE channel's leading '_' decodes correctly.
  5. Group bits MSB-first into bytes (ASCII).
        MID  channel, bit offset 32  -> "grey{p41n73d"
        SIDE channel, bit offset 128 -> "_47_p1_0v3r_7w0}"
  6. Concatenate -> the flag.

No flag bytes are hardcoded; everything below is computed from the WAV's FFT
phase. The known flag is used ONLY in a final assert to validate the convention.
"""

import os
import numpy as np
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
WAV = os.path.join(HERE, "..", "handout", "painted_audio.wav")

N = 256              # opening block length (and FFT size)
MID_OFFSET = 32      # bit offset for the MID channel
SIDE_OFFSET = 128    # bit offset for the SIDE channel
MID_LEN = 12         # "grey{p41n73d"
SIDE_LEN = 16        # "_47_p1_0v3r_7w0}"

EXPECTED = "grey{p41n73d_47_p1_0v3r_7w0}"


def phase_bits(block):
    """First-N-sample FFT -> one bit per bin via inverted sign-of-imag(>=0)."""
    spectrum = np.fft.fft(block)
    raw = (np.imag(spectrum) >= 0).astype(int)  # 1 where imag >= 0
    return 1 - raw                               # INVERT: text is opposite polarity


def bits_to_ascii(bits, bit_offset, n_bytes):
    """Read n_bytes starting at bit_offset, MSB-first per byte."""
    out = []
    for b in range(n_bytes):
        start = bit_offset + b * 8
        value = 0
        for bit in bits[start:start + 8]:
            value = (value << 1) | int(bit)
        out.append(chr(value))
    return "".join(out)


def main():
    samplerate, data = wavfile.read(WAV)
    assert data.ndim == 2 and data.shape[1] == 2, "expected stereo WAV"

    left = data[:N, 0].astype(np.float64)
    right = data[:N, 1].astype(np.float64)

    mid = (left + right) / 2.0
    side = left - right

    mid_bits = phase_bits(mid)
    side_bits = phase_bits(side)

    mid_text = bits_to_ascii(mid_bits, MID_OFFSET, MID_LEN)
    side_text = bits_to_ascii(side_bits, SIDE_OFFSET, SIDE_LEN)

    flag = mid_text + side_text

    print(f"samplerate         : {samplerate} Hz, samples used: {N}")
    print(f"MID  @ bit {MID_OFFSET:<4d}     : {mid_text!r}")
    print(f"SIDE @ bit {SIDE_OFFSET:<4d}     : {side_text!r}")
    print(f"FLAG               : {flag}")

    assert flag == EXPECTED, f"derived {flag!r} != expected {EXPECTED!r}"
    print("OK: derived flag matches expected byte-for-byte.")


if __name__ == "__main__":
    main()
