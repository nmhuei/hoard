# kitty kitty meow meow — Forensics — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{f0r3nsic_@nalysis#}`

## 1. Solve script

Manual solve — no script required. See `solve/README.md`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`meow.jpg` is a valid JPEG with the flag appended in plaintext after the JPEG end-of-image marker (`\xFF\xD9`). Image viewers stop at the marker and display the cat photo normally; `strings meow.jpg | grep boroCTF` (or a hex tail) immediately reveals the flag in the 28 bytes of trailing data. No steganography, no encoding, no password — just bytes past the EOF marker.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~2 min (T0 triage, `strings` one-liner).

## 4. Steering / particular prompts (chain of thought)

Standard T0 forensics triage: `file` → `strings` → hex tail. The `strings` grep hit the flag immediately; hex confirmation showed it trailing the `\xFF\xD9` JPEG terminator. No further steps required.
