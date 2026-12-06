# Can you see through the matrix!  ·  3 points  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/10) (login required).

> Download the file MD5 sum: 3ef781db266614f810d312b19fa0e1ef

## Handout
```
handout/
└── 3ef781db266614f810d312b19fa0e1ef.zip
```

## Analysis
- `attempt-codex-01`: ZIP contains a 1280x900x32 BMP. The BMP has a 634880-byte trailer after the pixel array; rendering that trailer as 1280x496 grayscale and subtracting per-column mean reveals the flag line at the bottom.
- Candidate queued in `meta.yml`: `FLAG-3C6006025363BB537A6121F241BDF0CB` (low confidence only because the final flag was visually read from the generated glyph image; see `solve/attempt-codex-01/analysis/solve_flagline.png`).

## Dead ends
- Simple raw string search and packed channel LSB scans did not find `FLAG-`; the useful layer was the BMP trailer, not alpha or normal RGB LSB data.
