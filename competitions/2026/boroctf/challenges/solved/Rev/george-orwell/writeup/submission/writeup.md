# George Orwell — Rev — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{AHK_1s_lIs+eni4g}`

## 1. Solve script

`solve/decode.py` — decodes the `Chr()` codepoint sequence extracted from the binary's embedded AHK source; no execution of the binary required.

## 2. TL;DR — vuln + how to solve (≤100 words)

`big_brother` is a compiled AutoHotkey PE. Compiled AHK binaries embed their source as plaintext, so `strings` recovers it in full. The source registers a hotstring on `iloveboroctf` that builds the flag from `Chr()` codepoints (decimal ASCII). Mapping each codepoint through `chr()` in Python yields `boroCTF{AHK_1s_lIs+eni4g}`. Entirely static — no Windows execution needed.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~5 min (one attempt, fully static).

## 4. Steering / particular prompts (chain of thought)

Identified the AHK runtime from the `AutoHotkey` import string, then ran `strings` to recover the embedded script. Recognised the `Chr()` sequence as trivial ASCII encoding and decoded it inline with Python `chr()`.
