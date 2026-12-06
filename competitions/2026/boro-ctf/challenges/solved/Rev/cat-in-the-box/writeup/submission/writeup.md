# Cat in the ... Box? — Rev — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{lEts_gO_B3y0nd_b1nar1e$}`

## 1. Solve script

`solve/solve.py` — pure static analysis via `pyelftools`; no execution of the binary required.

## 2. TL;DR — vuln + how to solve (≤100 words)

Stripped PIE ELF. `main` uses CRT ($i \bmod 14 = 1$, $i \bmod 3 = 2$) to select index 29 from a pointer table, then calls an overridden `connect()` that XOR-decodes URL fragments in `.rodata` using that entry as the key. The pointer table is populated by `R_X86_64_RELATIVE` relocations (raw bytes are zeros). Parse `.rela.dyn` to resolve index 29 → key `"ymweyc"`, XOR-decode prefix/suffix → `https://files.catbox.moe/ymweyc.txt`, fetch the file to get the flag.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, one session (~20 min).

## 4. Steering / particular prompts

Key insight: segfault on run suggested the flag was never local — look for network I/O in the binary. Identified the `connect()` override in Ghidra. Recognised that `.data` pointer table read as zeros → must parse `.rela.dyn` addends. Static reconstruction of the URL without executing any untrusted code (safe on host, no sandbox needed for the solve script itself).
