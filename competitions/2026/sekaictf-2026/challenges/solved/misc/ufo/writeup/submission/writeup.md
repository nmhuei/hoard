# ufo — Misc

**Flag:** `SEKAI{clankedormiscgod}`

## 1. Solve script

`writeup/submission/solve/solve.py` (self-contained, zero dependencies, Python 3.8+).

## 2. TL;DR (≤100 words)

The APK (`com.krauq.universalfileopener`) embeds a QR v1 payload split across five
21×21 bitmap layers in `r7/m0.java`. Each layer's 56-byte array is XOR-masked with
a Murmur3-derived PRNG keyed on `(layer, byte_index)`. OR-ing the five decoded layers
recovers the QR data modules (function patterns absent). Reading the 208-bit codeword
stream under QR mask pattern 5, then verifying with QR-L Reed-Solomon ECC (19 data +
7 ECC codewords, GF(256)), yields byte-mode text `clankedormiscgod`, wrapped as
`SEKAI{clankedormiscgod}`.

## 3. Model + time

**gpt-5.5** via Codex (misc/forensics-RE discipline). Single solve session,
approximately one hour of wall-clock time.

## 4. Steering / prompts

None — autonomous. The Codex agent performed APK decompilation, identified the
obfuscated byte arrays and mask function in `r7/m0.java`, implemented the full
Python decoder, and self-verified the flag via a nonce round-trip before submission.
