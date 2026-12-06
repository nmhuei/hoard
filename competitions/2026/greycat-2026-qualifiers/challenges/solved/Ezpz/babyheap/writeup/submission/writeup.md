# babyheap — Ezpz — 100 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.
> Generated only after the operator confirms the flag was accepted. At end of competition all
> Submission Writeups are collected into one category-arranged ZIP (`toolkit/package-submissions.sh`).
> A **curated** `solve/` (only the scripts/artifacts that actually capture the flag) is ported
> here at flag-confirm time — *not* a mirror of the messy working `solve/` (D3).

**Flag:** `grey{b4by_st3p5_1n_babY_h34P!}`

## 1. Solve script
See `solve/exploit.py` (curated — the pwntools script that captures the flag).
Run remote with `HOST=<h> PORT=<p> python3 exploit.py REMOTE` (auto-retries up to 25
fresh ASLR draws). Needs only the handout `babyheap` binary for symbols; libc is leaked
at runtime, so no libc file is required.

## 2. TL;DR — vuln + how to solve (≤100 words)
The `Greycat` constructor does an unbounded `cin >> name` into `char name[32]`. The object
lays out `legs`, `name[32]`, then a `speak` function pointer 36 bytes (0x24) past the start
of `name`, so the read overflows directly into `speak`. Menu option `6767` leaks `&malloc`,
giving `system = malloc - 0x54330` (Ubuntu 22.04 glibc 2.35). Overwrite `name` with
`"/bin/sh\0"` + padding + `p64(system)`; `talk()` then calls `speak(name)` = `system("/bin/sh")`
for a shell. `cin >>` stops at whitespace, so reconnect for a fresh ASLR draw if the address
contains one.

## 3. Model used + how long it took
Model: Claude Opus 4.8 (`solved_by: claude/opus T4`; ATTEMPTS logs the working run as
`claude/opus T3`). Time: time not recorded (no wall-clock captured; single attempt logged
2026-05-30 10:24, working locally + remote-sim, live `nc` confirmed by operator).

## 4. Steering / particular prompts (chain of thought)
Triage from the C++ source: spotted `cin >> name` into a fixed `char name[32]` and reasoned
the struct layout placed a `speak` function pointer at +0x28 (offset 0x24 past `name`),
making the overflow a one-shot function-pointer hijack. Recognised menu option `6767`
(`cout << (void*) malloc`) as a deliberate libc leak, fixing `system` via the known
`malloc - 0x54330` delta. Key operational insight that mattered: `cin >>` truncates on
whitespace bytes (0x09–0x0d, 0x20), so the randomised `system` address occasionally breaks
the write (~1-in-10) — solved by detecting bad bytes and reconnecting for a fresh ASLR draw
(25 retries). Payload front-loads `/bin/sh\0` because `talk()` passes `name` itself as the
argument to the hijacked pointer.
