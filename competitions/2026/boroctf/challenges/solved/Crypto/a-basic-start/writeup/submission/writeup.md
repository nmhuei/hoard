# A basic start — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{B@5ics_0f_B@si6s}`

## 1. Solve script
`solve/solve.py` — implements basE91 decode inline and extracts the flag from the decoded plaintext.

## 2. TL;DR — vuln + how to solve (≤100 words)
`chal.txt` has two blobs: a base64 "before" section (decodes to hackers saying they'll "move to another base encoding") and an "after" blob using a symbol-rich charset. The charset — including `[`, `]`, `|`, `"`, `{` — matches **basE91** (91-character printable ASCII encoding). Implemented a standard basE91 decoder, applied it to the second blob, and read the flag from the decoded chat text.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (1M context). Time: ~10 min (1 attempt).

## 4. Steering / particular prompts (chain of thought)
"Rule out Ascii85 (no `[`/`]` in its alphabet), fingerprint the charset against lesser-known base-N schemes, identify basE91 as the match, implement the decode spec directly without a library."
