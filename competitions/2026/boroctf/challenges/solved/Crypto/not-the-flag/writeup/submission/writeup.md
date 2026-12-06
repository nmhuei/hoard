# Not the Flag — Crypto — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{th1$_is_n0t_not_th3_fl@g}`

## 1. Solve script

`solve/solve.py` — XORs each ciphertext byte with `0xFF` (bitwise NOT) and prints the flag.

## 2. TL;DR — vuln + how to solve (≤100 words)

The 33-byte hex ciphertext is the flag with every bit flipped (bitwise NOT, i.e. XOR with `0xFF`). The challenge title "Not the Flag" is a literal hint: apply NOT to recover it. Single-byte XOR brute force over all 256 keys confirms `0xFF` is the only key yielding printable ASCII with the `boroCTF{` prefix. Decryption = one line: `bytes(b ^ 0xFF for b in ciphertext)`.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~2 min (T0 trivial solve, done inline).

## 4. Steering / particular prompts (chain of thought)

Title pun ("not") → try bitwise NOT immediately. No steering needed beyond reading the challenge description; the pun is unambiguous. Confirmed with assert in solve script.
