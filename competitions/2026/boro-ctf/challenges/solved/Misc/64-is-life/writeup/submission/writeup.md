# 64 is life — Misc — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{s1xty_f0ur_b3auty}`

## 1. Solve script

`solve/solve.py` — reads `extracted/ctf_chunks/`, decodes filenames as Base64-of-index to sort chunks, strips the `40` padding from each file's content, reassembles the one-char-per-file payload, then Base64-decodes the result to the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

`64.zip` unpacks to 64 small files. Each **filename** is `base64(integer index)` encoding the chunk's sort order. Each file's content is one Base64 character followed by literal `40` padding. Sort by decoded index, take the leading character of each non-padding chunk, concatenate to get `Ym9yb0NURntzMXh0eV9mMHVyX2IzYXV0eX0=`, then Base64-decode that string to recover the flag. Double Base64: filenames hide order, content hides the flag.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~5 min (single attempt, T0).

## 4. Steering / particular prompts

Immediate observation: filenames look like Base64 → decoded to integers → clear ordering scheme. Content inspection showed fixed-size 3-byte files with a `40` suffix acting as padding. Concatenating first chars in sorted order yielded a valid Base64 string that decoded cleanly to the flag.
