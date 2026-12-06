# Two words, One problem — Pwn — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{I_c@n_7ix_tH%s}`

## 1. Solve script

`solve/solve.py` — pwntools script that overflows `non_constant` into `constant`, then triggers the flag check.

## 2. TL;DR — vuln + how to solve (≤100 words)

Source provided. `change()` calls `gets(non_constant)` — unbounded stack write. On the stack, `non_constant` (rbp-0x90) and `const constant` (rbp-0x60) are 48 bytes apart. Writing 48 bytes of padding followed by `"boroCTF\x00"` overflows into `constant`, overwriting it despite the `const` qualifier (stack `const` is compile-time only, no hardware enforcement). Then selecting option 1 runs `strcmp(constant, "boroCTF")`, which now passes, printing the flag.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~10 min (one attempt).

## 4. Steering / particular prompts (chain of thought)

Source was provided — read `two.c` first; spotted `gets()` as the primitive immediately. Checked the stack offset between the two buffers via binary disassembly (rbp-0x90 vs rbp-0x60 = 48-byte gap). Built the overflow payload and confirmed against remote.
