# Qwerty! — Crypto — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{typ0_m4st3r}`

## 1. Solve script

`solve/solve.py` — decodes the ciphertext via ROT47 then QWERTY right-shift reversal and asserts
consistency with the recovered flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

Two-layer substitution: ROT47 (hinted by "rot in hell") then a QWERTY right-shift typo (each
key struck one column right on a US keyboard, hinted by "Qwerty!" + "typos"). Decode: undo
ROT47 (self-inverse, period 94) to get the typo'd text, then shift each character one key left
on the QWERTY layout. Shift-state ambiguity is resolved by the `boroCTF{...}` flag format
constraint, yielding `boroCTF{typ0_m4st3r}` — uniquely consistent with all 20 ciphertext
characters.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 attempts, approximately 15–20 min total.

## 4. Steering / particular prompts

Read the flavour text for cipher hints first ("rot in hell" → ROT47; "Qwerty! / typos" →
keyboard right-shift). Attempt 01 missed the Shift-state nuance and produced `boroctf{typ0)m4st3r]`
(wrong braces/underscores). Attempt 02 explicitly modelled both Shift labels of each right-neighbour
key and used the flag format as a structural constraint to pin the correct casing — yielding the
unique self-consistent plaintext.
