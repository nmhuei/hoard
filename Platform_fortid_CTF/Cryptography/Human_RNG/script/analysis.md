# Technical Analysis: Human RNG (Cryptography & Side-Channel)

## 1. Executive Summary
- Challenge: `Human RNG` (`Platform_fortid_CTF`, author: ipaljak, laragrr).
- Target: Recover flag `FortID{<44-body-chars>}` from `ciphertext.png` and `bitstream.txt`.
- Core vulnerability: Video side-channel of human typing 1,681 keys corresponding to QR Code Version 6-H modules.

## 2. Hardware and Acceleration Setup
- Device: NVIDIA GeForce RTX 3050 Laptop GPU (6GB VRAM, CUDA 12.4, sm_86).
- Compiler: GCC 16.2.0 (`-O3 -march=native`), NVCC (`-O3 -arch=sm_86`).
- Throughput:
  - CPU C implementation: 2.2 million Reed-Solomon evaluations/sec.
  - CUDA GPU kernel: **266.6 million evaluations/sec** (774.8 million combinations evaluated in 2.91 seconds).

## 3. Mathematical QR and Reed-Solomon Geometry
- QR Version 6-H:
  - Module grid size: $41 \times 41 = 1,681$ modules.
  - Interleaved Reed-Solomon blocks: 4 independent blocks of $n=43, k=15, 2t=28$ over $GF(2^8)$ ($fcr=0, prim=0x11d$).
  - Total data codewords: 60 (15 per block).
  - Total error correction codewords: 112 (28 per block).
  - Total bits: 1,376 codewords bits + 7 remainder bits = 1,383 bits.
  - Function modules: 298 constant bits (Finder, Timing, Alignment, Version, Format).

## 4. Decoupled Block Dependencies
The QR bit interleaving maps the 44-character flag body $c_0 \dots c_{43}$ into the 4 blocks as follows:
- **Block 0 (Data bytes 0..14):**
  - Mode (4b) + Length (8b) + `FortID{` (56b) + $c_0 \dots c_5$ (48b) + high 4 bits of $c_6$ (4b).
  - Ground truth prefix: First 8 data bytes known with 100% certainty.
  - Depends only on: $c_0, c_1, c_2, c_3, c_4, c_5$, and $c_6 \gg 4$.
- **Block 1 (Data bytes 15..29):**
  - Low 4 bits of $c_6$ + $c_7 \dots c_{20}$ + high 4 bits of $c_{21}$.
- **Block 2 (Data bytes 30..44):**
  - Low 4 bits of $c_{21}$ + $c_{22} \dots c_{35}$ + high 4 bits of $c_{36}$.
- **Block 3 (Data bytes 45..59):**
  - Low 4 bits of $c_{36}$ + $c_{37} \dots c_{43}$ + `}` (8b) + Terminator (4b) + Pad bytes (`0xec, 0x11, ...`).
  - Ground truth suffix: Bytes 8..14 known with 100% certainty (`0xd0, 0xec, 0x11, 0xec, 0x11, 0xec, 0x11`).
  - Depends only on: $c_{36} \ \& \ 0x0f$ and $c_{37} \dots c_{43}$.

## 5. Cached Signal Processing Artifacts
- `audio.wav`: Audio track filtered with 4th-order Butterworth bandpass (2,000 - 10,000 Hz).
- `v_top.npy`, `v_bot.npy`: Farneback optical flow velocity signals for top and bottom key clusters across 5,259 frames.
- `aligned_f.npy`: Banded Dynamic Programming aligned feature vector for all 1,681 keystrokes.
- `block_data.h`: Precomputed masks, ciphertext bits, and optical flow weights for all 4 Reed-Solomon blocks.

## Follow-up investigation

The challenge remains unsolved. See `../writeup/README.md` for the reproducible investigation and limitations. The original optical alignment is exactly recoverable as standardized top velocity minus standardized bottom velocity, sampled at repeated frame indices: 293 zero-step transitions, longest identical-frame run 34. The supplied B0 exhaustive search omitted high nibble 5; the corrected 1,162,261,467-candidate search is saved in `b0_all_nibbles.cu`. Its best prefix is `psp_pj` (h=5, score ~177.15), not an established English flag fragment. Clipped scoring, a measured key-transition prior, alternate alignment, and constrained RS soft decoding did not recover an accepted flag.

The redacted keystream prevents independent `encrypt.py` verification. Original ciphertext and bitstream remain unchanged. No flag saved, hoarded, or submitted. `solver/solve.py` now provides diagnostics, heuristic soft decoding, and a strict independent-key verification path; it is not a completed recovery solution.
