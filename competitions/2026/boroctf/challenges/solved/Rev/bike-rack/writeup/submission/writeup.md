# Bike Rack — Rev — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{R@nd00M_YZ42u%ym}`

## 1. Solve script

`solve/solve.py` — reconstructs the PIN from startup `memmove`/`strncat` ops on static strings, then reproduces the encoder (every-4th-char compression + running-sum charset walk) to recover the flag without running the binary.

## 2. TL;DR — vuln + how to solve (≤100 words)

Stripped x86-64 ELF, no symbol names. Ghidra decompile shows `main` is a pure encoder (no win/lose branch): it takes a PIN, keeps every 4th char, and walks a 152-byte charset with a running digit sum. The correct PIN is built at startup by shifting a static string left 8 bytes and appending 11 chars of a second string. Extracting those strings from the decompile and reproducing the encoder in Python yields the flag directly. Verified by feeding the recovered PIN to the real binary in sandbox.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, estimated 20–30 min.

## 4. Steering / particular prompts

Headless Ghidra via `sandbox/box` + `toolkit/ghidra_scripts/DecompileAll.java` — one-shot decompile of all functions. Key pivot: noticed the binary had no comparison branch, looked for startup data-construction instead of trying to reverse a check. Flagged the `memmove`/`strncat` pair on static strings as PIN-construction, not a decoy. Flaky inline pipe output required file-redirected verification (`< pin.txt > out.txt`) to confirm the flag.
