# Retinal Burn — Forensics — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{0W_^MY_E7ES!}`

## 1. Solve script
`solve/solve.py` — opens `burn.png` with numpy/Pillow, applies a strict blue-only Boolean mask (`R==255 & G==255 & B<255`), renders the isolated layer, and prints the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)
`burn.png` hides flag text in near-white pixels where only the blue channel is depressed by 1–2 steps against a pure-white background. Two deliberate decoy layers (red-channel text `fakeCTF{I_HATE_RED}` and all-gray `FAKE_FLAG` watermarks) mislead naive contrast amplification. Strict per-channel Boolean masking (`R==255 & G==255 & B<255`) isolates the blue-only layer and renders the flag cleanly. Prefix casing in the image (`BoroCTF{`) differs from the competition format; normalised to lowercase `boroCTF{`.

## 3. Model used + how long it took
Model: Claude Opus 4.8. Time: ~3 attempts, approximately 30–45 min total (two attempts on channel separation, one on casing normalisation).

## 4. Steering / particular prompts (chain of thought)
Theme ("Retinal Burn", "TOO BRIGHT!!!") steered toward near-white steganography. Key escalation: initial contrast amplification was foiled by overlapping decoy layers, which prompted switching to strict per-channel deviation masking to enumerate each layer independently. Final correction: embedded prefix `BoroCTF{` was rejected; grepping other accepted flags in the comp confirmed lowercase `boroCTF{` is the required format.
