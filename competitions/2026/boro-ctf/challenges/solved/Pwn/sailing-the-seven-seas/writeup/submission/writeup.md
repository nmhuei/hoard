# Sailing the Seven Seas — Pwn — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{Sp1a5h#_w!th_Tcache3}`

## 1. Solve script

`solve/solve.py` — connects to remote, leaks heap and libc via UAF reads, poisons tcache to overwrite `__free_hook` with `system`, then calls `free(chunk_with_"/bin/sh")` for a shell.

## 2. TL;DR — vuln + how to solve (≤100 words)

`sail.c` calls `free(fleet[i])` without zeroing the pointer, creating a UAF. The Inspect menu (printf) leaks the freed chunk's tcache `fd` (heap address), and freeing 8 chunks overflows tcache into the unsorted bin, leaking a `main_arena` pointer (libc base). With both leaks, we overwrite a freed chunk's `fd` to `__free_hook`, `malloc` twice to land on the hook, write `system`, then `free` a chunk containing `"/bin/sh"` — yielding a shell.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Two attempts: attempt-01 got stuck on false blockers from qemu/Rosetta artefacts; attempt-02 cleared them and solved on remote. Total wall time: ~2 sessions.

## 4. Steering / particular prompts (chain of thought)

Key pivot: attempt-01 mapped the full bug and had all primitives confirmed but concluded "scanf mallocs a 0x90 chunk, collision" and "safe-linking fd mangle." Both were qemu/Rosetta artefacts. Steering for attempt-02: "treat the remote as the only faithful target (ASLR off, deterministic); verify each blocker independently on remote before accepting it as real." Confirmed `setbuf(stdin,NULL)` → zero heap allocs in scanf; confirmed un-mangled `fd` by comparing the leaked value to known chunk addresses. Once both blockers were falsified, the standard tcache-poison chain ran cleanly.
