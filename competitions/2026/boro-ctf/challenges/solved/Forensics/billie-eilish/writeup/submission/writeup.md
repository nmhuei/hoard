# Billie Eilish — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{im_a_good_guy}`

## 1. Solve script

Manual solve — no script. See `solve/README.md` and the reproduction one-liner in the archive writeup.

## 2. TL;DR — vuln + how to solve (≤100 words)

`billie.jpg` has a ZipCrypto-encrypted ZIP appended after the JPEG EOI marker (`binwalk` detects `PK` at offset 134843). Crack the password with `fcrackzip -u -D -p rockyou.txt` → `badguy`. Extract the inner `eilish.png` (actually a JPEG). All metadata/steganography tools find nothing; the flag is literally printed on the t-shirt in the rendered AI-generated image of Billie Eilish. Read it visually from an upscaled crop.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~15 min.

## 4. Steering / particular prompts

`binwalk` as first triage on the JPEG to find the appended ZIP; `fcrackzip` with rockyou for ZipCrypto; when all automated tools (strings, exiftool, steghide, zsteg, binwalk on the inner file) came up empty, interpreted the challenge hint "what's on the inside" as the *visual* content and rendered + cropped the image to read the flag off the shirt.
