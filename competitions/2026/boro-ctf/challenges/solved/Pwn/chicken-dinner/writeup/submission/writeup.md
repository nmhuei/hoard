# Chicken Dinner — Pwn — 300 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{H0LY_Y0U_@R3_TH3_G04T}`

## 1. Solve script

See `solve/solve.py` (curated). Run against remote: `python3 solve.py remote`.
Requires: pwntools, plus `dinner_party` + `libc.so.6` in the same directory.

## 2. TL;DR — vuln + how to solve (≤100 words)

`make_speech()` has a stack BOF (reads 1024 B into a 136-byte buffer) guarded by a canary. Seccomp kills `execve`/`execveat` so only ORW works. The server forks per round; children inherit the parent's canary. A wrong canary guess kills the child (PID drops); a correct byte lets it survive (PID climbs) — this gives a byte-at-a-time brute inside one TCP connection (~460 s, under the 600 s jail). Then `puts(puts@got) + ret2main` leaks libc; a final ORW chain uses the binary's `xchg rdi,rax` gadget to forward `open()`'s fd into `read()`, extracting `/app/flag.txt`.

## 3. Model used + how long it took

Model: **claude-opus-4-8 (1M context)**. Time: approximately **2 Claude sessions on 2026-06-15** (~2–3 hours wall-clock). Attempt-claude-01 built the full chain but stalled on oracle timing; attempt-claude-02 tuned the inter-packet delay and recv anchoring to land within the jail budget.

## 4. Steering / particular prompts (chain of thought)

- Initial framing: "no shells at the table" → immediately flag seccomp ORW constraint; `checksec` confirmed no PIE, which narrows gadget search to the binary.
- Key pivot (attempt-01 → attempt-02): the stall was diagnosed as the brute exceeding the ~600 s jail. The fix was collapsing two round-trips (speech + set_table) into one by sending `b"2\n" + payload` then sleeping 60 ms before `b"1\n"` — halving the per-guess cost.
- `xchg rdi, rax` discovery: when stage-2 produced 256 NUL bytes (fd was not 3 as assumed), the model noticed `open()` returns the fd in `rax` and located the binary gadget to move it into `rdi` without knowing the fd value.
- `resync()` escape hatch: TCP-coalesce occasionally caused the server's `read()` in `make_speech` to slurp the following `1\n`, desyncing the recv loop. Adding drain + invalid-choice `9\n` + re-anchor on `> ` made these non-fatal.
