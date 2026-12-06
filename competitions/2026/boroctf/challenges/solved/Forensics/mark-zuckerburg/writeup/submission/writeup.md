# Mark Zuckerburg — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{M3+a_d@ta_1s_M7_Fa40rite}`

## 1. Solve script

Manual one-liner — no script file. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The flag was embedded verbatim in the `tiff:Model` XMP metadata field of `Mark-Zuckerberg.png` — the exact field that records a camera's model name. The challenge title ("Meta") and description ("what model camera") both directly hint at image metadata. Running `strings handout/Mark-Zuckerberg.png | grep -oE "boroCTF\{[^}]*\}"` returned the flag immediately. No decoding, steganography, or further analysis required.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 min (single attempt, immediate flag on `strings`).

## 4. Steering / particular prompts (chain of thought)

Standard forensics triage order: metadata first. The challenge title "Mark Zuckerburg" + "Meta" and the description asking for "what model camera" made `tiff:Model` the obvious first target. Used `strings` with a flag-pattern grep since `exiftool` was not available on the host. Single unique match confirmed.
