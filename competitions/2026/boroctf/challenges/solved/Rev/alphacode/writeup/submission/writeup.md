# AlphaCode — Rev — 300 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{r3verse_by_guessncheck}`

## 1. Solve script

`writeup/submission/solve/solve.py` (requires `ac.py` in the same directory) — builds the AlphaCode gauntlet program and submits it to the remote; prints the flag when all 3 grader runs pass.

## 2. TL;DR — vuln + how to solve (≤100 words)

The challenge ships an undocumented stack-based esolang ("AlphaCode", `.ac` files). We reverse-engineered the language by probing the remote oracle: brute-forced all two-letter opcodes to find the valid set (`zm di fi fr dp fo dx ex`), then characterised each opcode's stack effect. The crux was `dx` — a backward-walk through input history — which lets a program access inputs out of read order. We encoded the required output template (`Hello I am {in3}...`) into a generator, submitted via gauntlet option [2], and the server returned the flag when all 3 test cases passed.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 sessions (~45 min total; attempt-01 explored the encoding, attempt-02 cracked the input-ordering with `dx` and landed the flag).

## 4. Steering / particular prompts

"Treat the esolang like a black-box API: first enumerate all valid opcodes by brute-force, then isolate each one's stack effect in a minimal test program before composing." The key steering moment was recognising that `fi fi fi` followed by `dx` cycling was the only way to reorder inputs, after linear approaches failed on the third test case.
