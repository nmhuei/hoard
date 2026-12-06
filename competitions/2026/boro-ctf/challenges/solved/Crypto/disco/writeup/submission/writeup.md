# Disco — Crypto — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{nEv3r_l0$e_YoU4_Be@t}`

## 1. Solve script

`solve/solve.py` — opens `dance.png`, samples the center pixel of each 100×100 color block (4 cols × 3 rows = 12 blocks), concatenates the R, G, B bytes, strips null padding, and prints the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

`dance.png` is a 400×300 image composed of 12 solid-color 100×100 blocks. The RGB triplet of each block encodes 3 ASCII characters; reading blocks left-to-right, top-to-bottom concatenates the flag with null padding. The "hexagonal colors" hint points directly at hex color codes = raw byte values = ASCII text. Solved by sampling one pixel per block with Pillow, converting the RGB tuple to bytes, concatenating, and stripping trailing `\x00`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~5 min.

## 4. Steering / particular prompts

Prompt was: identify what the block colors encode — "hexagonal" → hex color codes → ASCII bytes. Once the encoding was named, the solve script was straightforward Pillow sampling.
