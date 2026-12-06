# So Many Layers — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{L!k3_aN_0n1on^}`

## 1. Solve script

`solve/solve.py` — pure Python, no dependencies beyond the standard library.

## 2. TL;DR — vuln + how to solve (≤100 words)

The challenge description contains 64 space-separated 8-bit binary tokens. Decode binary → ASCII yields 64 hex characters; decode hex → bytes → ASCII yields a Base64 string; Base64-decode gives the flag. Three layers: binary, hex, Base64. Recognise each encoding by its character-set alphabet, peel one layer at a time.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~5 min (single attempt, no iteration needed).

## 4. Steering / particular prompts

Observed "Makes me cry" + "So Many Layers" → layered encoding. Inspected the blob's character set (only `0`/`1` in 8-bit groups) → binary first. After each decode, inspected the output's alphabet to identify the next layer automatically.
