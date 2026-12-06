# Crazy Cat Lady  ·  2 points  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **2** points. [Challenge page](https://ringzer0ctf.com/challenges/296) (login required).

> Image-only steganography challenge — the challenge content is the embedded image (no text prompt). Analyse `handout/6981cdaa2a3e327811985683a596c916.png` for the hidden flag.

## Handout
```
handout/
└── 6981cdaa2a3e327811985683a596c916.png
```


## Analysis

- Codex attempt 01: red-channel bit 2 / `r2_xor_g2` reveals a large rendered flag-like string; exact characters need visual confirmation from the generated row crops in `solve/attempt-codex-01/visuals/`.
- Codex attempt 01: broader per-row OCR/morphology sweep produced low-confidence visual-read candidate `FLAG-cYNTUHinesBWyNwfeRyESaYzlCJj`; nonce reproduction passed locally, but a human/platform check should confirm exact glyphs.

## Dead ends

- Codex attempt 01: byte-aligned strings, broad LSB extraction, and `zsteg -a` did not produce a clean textual `FLAG-...`; the payload appears visual rather than byte-stream encoded.
