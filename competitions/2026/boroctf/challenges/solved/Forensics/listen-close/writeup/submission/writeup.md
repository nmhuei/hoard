# Listen Close — Forensics — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Sp3c^R0}`

## 1. Solve script

`solve/README.md` — manual visual solve; no script required. See the `sox` spectrogram command in the archive writeup.

## 2. TL;DR — vuln + how to solve (≤100 words)

`chal.wav` hides text in its spectrogram: broadband noise strokes paint `boroCTF{Sp3c^R0}` across the 2–8 kHz band over 10 seconds. Run `sox handout/chal.wav -n spectrogram -o spec.png -x 3000 -y 1200 -z 90` (or scipy STFT) and read off the characters. The closing `}` is the trickiest glyph — at low resolution it resembles `3`. Zoom the final 0.7 s segment to confirm. No other steganographic channel is present (LSB clean, no trailing chunks).

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~3 attempts; flag confirmed by operator submission.

## 4. Steering / particular prompts (chain of thought)

Flavour text "read between the lines" → immediately tried spectrogram. Primary challenge was glyph ambiguity on the final character: `}` vs `3`. Multiple zoom passes at different window sizes resolved it. The caret `^` (7.15–7.9 s) was also checked carefully — symmetric inverted-V with no crossbar confirms `^`, not `A`.
