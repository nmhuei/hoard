# my_greycat — Ezpz — 100 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `grey{d1d_y0u_s33_mY_gr3yc4t5?}`

## 1. Solve script
See `solve/solve.py` (curated — the single script that captures the flag). It reads only
the handout binary `handout/main`, reconstructs the payload, and writes `data.bin` (the MP4).
Frame extraction + OCR/visual read is then trivial:
```bash
ffmpeg -i data.bin frames/%04d.png        # 379 frames (GreyCTF 2026 trailer)
# flag is on-screen text in frame 0243 (~8.1 s), bottom-right corner
```

## 2. TL;DR — vuln + how to solve (≤100 words)
`main` holds two 6,401,257-entry uint32 tables (`cs` bases @0x4020, `ds` exponents @0x186f3e0)
and emits `out[i] = pow(cs[i], ds[i], 257) & 0xFF` per byte via a naive inner multiply loop
that would run up to ~4.3e9 iterations/byte — never finishing. Recognising it as modular
exponentiation is the solve: Python's `pow(c, d, 257)` evaluates each byte in O(log d).
The 6.4 MB output is an MP4 (the event trailer); the flag is rendered as on-screen text in
frame 0243, read via ffmpeg frame extraction + Tesseract OCR + full-res visual check.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (claude/opus, tier T1). Time: not recorded (single-session solve,
2026-05-30 ~10:28).

## 4. Steering / particular prompts (chain of thought)
Decompile `main` in Ghidra → recover the inner loop `r=1; for _ in range(ds[i]): r=(r*cs[i])%257`
and the three key addresses (n @0x30da784, cs @0x4020, ds @0x186f3e0). Two insights drove it:
(a) 257 is prime, so the giant `ds` values are obfuscation (effectively mod 256) — the naive
loop is a DoS, not real work; lift it to `pow(b,e,m)`. (b) The reconstructed bytes are an MP4
(`ftyp` magic) not random — treat the embedded array as an encoded payload, then carve frames
and OCR for the on-screen flag.
