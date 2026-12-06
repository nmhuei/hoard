# Hidden but definitely not — Rev — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{I_H8_M@7ing_StR1ng5_cHals}`

## 1. Solve script

`solve/solve.py` — pure offline XOR decode; extracts the 34 encoded flag bytes from the disassembly and XORs each with `0x7`.

## 2. TL;DR — vuln + how to solve (≤100 words)

The binary hides both the password (`Rate5StarsBecauseGreatChallenge`) and the flag bytes as individual `mov BYTE PTR [rbp-N], imm8` instruction immediates in `main`'s prologue — `strings` returns nothing. On a correct password, the binary XORs each stored byte with `0x7` and prints the result. Disassemble `main`, collect the 34 immediates (starting at `[rbp-0x1a0]`), and XOR each with `0x7` offline — no binary execution needed.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~10 min (disasm extraction + byte-by-byte decode).

## 4. Steering / particular prompts (chain of thought)

`strings` yielded nothing useful → disassembled with `objdump -d` in the sandbox → identified the `mov BYTE PTR` prologue pattern as the hidden data source → located the `xor eax, 0x7` in the output loop → extracted the 34 immediates and inverted offline.
