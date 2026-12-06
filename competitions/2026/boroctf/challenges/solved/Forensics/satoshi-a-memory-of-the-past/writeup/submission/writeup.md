# Satoshi: A Memory of The Past — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{s4t0sh1_1n_th3_c4ch3}`

## 1. Solve script

`solve/decode.py` — XORs the 29 hardcoded stack-buffer integers from `satoshi_pulse_v2` with `0x42` to recover the flag offline; no execution required.

## 2. TL;DR — vuln + how to solve (≤100 words)

`Forgotten.zip` contains an ELF64 binary that simulates a FLUSH+RELOAD cache side-channel: it stores a 29-byte secret, XORs each byte with `0x42`, then leaks the bits as cache-timing differentials. The `demonic_logic` function is a red herring (only rescales timing values). Statically disassembling `main` reveals the 29 hardcoded integers; XORing each with `0x42` offline recovers the flag directly — no need to run the binary or interpret any timing output.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~10 min (single attempt, static analysis only).

## 4. Steering / particular prompts (chain of thought)

"Theme words (cache / pulse / memory) suggest a side-channel binary. Before running it, check whether the secret is statically recoverable: disassemble, find the buffer and XOR key, decode offline." Identified `demonic_logic` as misdirection early (it only perturbs timing magnitudes, not the plaintext), which confirmed the static path was sufficient.
