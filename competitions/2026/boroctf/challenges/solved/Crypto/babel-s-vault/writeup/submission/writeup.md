# Babel's Vault — Crypto — 300 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{oneSeedCipherInInfinity}`

## 1. Solve script

`solve/solve.py` — pure Python, no dependencies. Inverts `page_from_seed` to recover the note's seed, feeds that seed to `image_from_seed`, reads nonzero pixels as 3-digit decimal indices into `AUTHORSNOTE.txt`, concatenates the indexed characters to get the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

`babel.py` encodes integers to text (base 55) and to images (base 256) using a shared large offset constant $C$. `AUTHORSNOTE.txt` is a crafted 940-char page whose base-55 value $\approx 2C$, so its seed $s \approx C$. Feeding $s$ to the image function (which subtracts $C-1$) yields a near-zero integer; its base-256 RGB decomposition gives small nonzero pixel values. Treating each pixel $(r,g,b)$ as the index $r \times 100 + g \times 10 + b$ into the note and reading those characters spells out the flag.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~1 attempt, roughly 30 min.

## 4. Steering / particular prompts (chain of thought)

Recognised that both functions are mixed-radix base-conversion over a shared constant $C$ differing by $\pm 1$. Key step: treat `AUTHORSNOTE.txt` as an encoded integer, invert the base-55 strip to recover its seed, then observe that the offset arithmetic makes the image-function residual tiny — encoding pixel-as-index steganography back into the note.
