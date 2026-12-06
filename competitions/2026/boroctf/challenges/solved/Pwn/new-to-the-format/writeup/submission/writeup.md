# New to the Format — Pwn — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{%_0F_pEop!le}`

## 1. Solve script

`solve/solve.py` — connects to the remote, sends a dummy first input, then supplies the win function's address as a hex string for the `scanf("%lx")` → `call rax` gadget; regexes the flag from the response.

## 2. TL;DR — vuln + how to solve (≤100 words)

Remote-only binary with two bugs: (1) `printf(user_buf)` — classic format-string, used here only for black-box recon (dumping `.text` via `%9$s`+address payload and disassembling with Capstone to find the win function); (2) `scanf("%lx", &target); call rax` — unconditional arbitrary indirect call on a user-supplied hex value. ASLR is disabled on the remote (PIE base fixed at `0x555555554000`), making all addresses deterministic. Exploit: send anything as the first input, then send `5555555552d3` as the second — the program jumps directly to the win function which reads and prints `./flag.txt`.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 sessions (attempt-claude-01 recon + solve; attempt-claude-02 re-verify).

## 4. Steering / particular prompts (chain of thought)

Black-box recon first: probe for format-string with `%p.%p.%p`, then check ASLR by leaking the same pointer across multiple connections (identical → ASLR off). Used the format-string `%9$s` + embedded address trick to dump and disassemble `.text` with Capstone in the absence of a handout binary. Identified the `call rax` gadget and win function, then collapsed the exploit to two inputs — the format-string interaction wasn't needed for the win.
