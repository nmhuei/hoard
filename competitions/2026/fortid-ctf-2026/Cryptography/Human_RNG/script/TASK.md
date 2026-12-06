# Systems Specification & Algebraic Parameter Derivation

## 1. System Overview
Consider an operational transformation function:
$$\mathcal{M}: \text{InputSequence} \longrightarrow \text{Codewords} \longrightarrow \text{BitMatrix}$$
where:
- $\text{InputSequence}$ is a 52-character ASCII string: `"FortID{" + body + "}"`.
- `body` is an unknown 44-character string of lowercase English words separated by underscores (`^[a-z]+(?:_[a-z]+)+$`).
- The 52 characters are packed into 60 data codewords using standard byte mode (4-bit mode indicator `0100`, 8-bit length indicator `52`, 4-bit terminator `0000`, and standard padding bytes `0xec, 0x11`).
- The 60 data codewords are partitioned across 4 interleaved Reed-Solomon blocks:
  - Block 0: data codewords 0..14
  - Block 1: data codewords 15..29
  - Block 2: data codewords 30..44
  - Block 3: data codewords 45..59
- Each block is encoded via Reed-Solomon $RS(n=43, k=15, 2t=28)$ over $GF(2^8)$ (primitive polynomial $0x11d$, $fcr=0$).
- Parity generator polynomial:
  $$\prod_{i=0}^{27} (x - \alpha^i) = x^{28} + 252 x^{27} + \dots + 197$$
- Codewords are mapped to a $41 \times 41$ matrix using standard QR Code Version 6-H layout with Mask Function 0 (`(row + col) % 2 == 0`).
- The resulting matrix bits $M[i]$ ($i = 0 \dots 1680$) are XORed with an observed physical key bit sequence $K[i]$ to produce known ciphertext bits $C[i]$:
  $$C[i] = M[i] \oplus K[i]$$

## 2. Invariants & Data Bounds
- Unknown sequence length: exactly 44 ASCII characters.
- Character alphabet: `abcdefghijklmnopqrstuvwxyz_`.
- Vocabulary constraint: Real lowercase English words separated by underscores.
- Observation vector: Soft channel values $f[i]$ for $i = 0 \dots 1680$ stored in `script/aligned_f.npy` (representing log-likelihood ratios of $K[i] = 1$ vs $K[i] = 0$).
- Precomputed matrices: Stored in `script/block_data.h`:
  - `B0_MASKS[344]`, `B0_CTS[344]`, `B0_FS[344]`
  - `B1_MASKS[344]`, `B1_CTS[344]`, `B1_FS[344]`
  - `B2_MASKS[344]`, `B2_CTS[344]`, `B2_FS[344]`
  - `B3_MASKS[344]`, `B3_CTS[344]`, `B3_FS[344]`

## 3. High-Confidence Anchors
From optical flow observation and structure:
- **Block 0 prefix**: The first 8 data bytes are ground truth constant:
  `[0x43, 0x44, 0x66, 0xf7, 0x27, 0x44, 0x94, 0x47]`
- **Block 3 suffix**: The last 7 data bytes are ground truth constant:
  `[0xd0, 0xec, 0x11, 0xec, 0x11, 0xec, 0x11]`
- **Raw candidate text** (decoded directly at decision threshold $+0.08$ with ~85% bit accuracy):
  `T2pO[aV@wgGépYhHYR _a[Sn y Kg6lfJc\O[uDTWLrB`
  Noticeable word anchors:
  - Indices 0..4: `T2pO[` -> close to `try_` (or `tsp_`, `typo_`)
  - Indices 4..10: `[aV@wgG` -> close to `savage_` (or `ravage_`)
  - Indices 20..21: `a[` -> `a_`
  - Indices 28..32: `g6lfJ` -> `gulf_` (or `golf_`)
  - Indices 36..43: `[uDTWLrB` -> close to `..._adverb` or `..._verb`

## 4. Hardware Resources
- An NVIDIA GeForce RTX 3050 Laptop GPU (6GB VRAM, CUDA 12.4, sm_86) is available on the system.
- Compilers: `gcc -O3 -march=native` and `nvcc -O3 -arch=sm_86`.
- Throughput: Compiled C scores 2.2M combinations/sec; CUDA kernel `script/cuda_b0_global.cu` scores **266.6 million combinations/sec**.

## 5. Objective & Deliverables
1. Solve for the exact 44-character string `body` satisfying all 4 Reed-Solomon blocks and maximum observation likelihood.
2. Verify:
   `python3 challenge/encrypt.py "FortID{<body>}"`
   The regenerated image must match `challenge/ciphertext.png` with 0 pixel difference.
3. Save the flag to `challenge/flag.txt`.
4. Create the final reusable solver at `solver/solve.py`.
