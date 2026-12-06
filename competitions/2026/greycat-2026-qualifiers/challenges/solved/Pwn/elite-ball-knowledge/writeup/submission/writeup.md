# elite ball knowledge  (Pwn — 551)

**Flag:** `grey{3l1t3_b4lL_kn0wLedge_is_just_more_syscalls}`

## 1. Solve script
- `solve_v2.py` — the winning one-shot exploit: ROP chain (offset 24, no effective canary) that does `openat2`→`io_uring_setup(NO_MMAP)`→hand-built hardlinked READ+WRITE SQEs in `.bss`→`io_uring_enter`, dumping `flag.txt` to stdout.
- `diag.py` — live one-shot oracle (`elfwrite` mode io_uring-WRITEs 16 bytes from `0x400000`, returns `\x7fELF`) used to confirm the redeployed host's kernel ≥6.5 actually honors `NO_MMAP`.

## 2. TL;DR — vulnerability & solution
Unguarded `fgets` stack overflow (offset 24, canary not on the vulnerable frame; static No-PIE so gadgets/`.bss` are fixed). A seccomp filter blocks syscalls 0–335 by number but defaults to ALLOW, so everything ≥336 — including `openat2` (437) and io_uring (425/426) — is permitted. Classic open/read/write ORW is dead, but io_uring does READ/WRITE as in-kernel *opcodes*, never issuing the blocked syscalls. `IORING_SETUP_NO_MMAP` (kernel ≥6.5) lets the ROP chain place the rings in fixed `.bss`, no `mmap` needed. Result: full ORW, flag printed.

## 3. Model & time
Solved with **Claude Opus** — ≈3.5–4 hours total.

## 4. Steering / prompts (chain-of-thought)
- "checksec says canary, but is it actually on the vulnerable frame? Confirm the offset to saved RIP before assuming anything." → found `A*24` lands on RIP, no effective canary, CET shadow stack not enforced.
- "The seccomp list blocks 0–335 with default ALLOW — what's *allowed* above that? open/read/write are gone; we need another way to move bytes." → the io_uring (425/426) + openat2 (437) insight, "more syscalls" = the title hint.
- "mmap is blocked too, so io_uring can't get its ring memory the normal way — is there a flag to supply our own?" → `IORING_SETUP_NO_MMAP` pointing rings at fixed `.bss`, turning it into pure ROP.
- "Local validation is impossible (Rosetta ENOSYSes io_uring/openat2) and the chain 'fast-closes' remotely — don't trust 'unsolvable'; re-establish ground truth after the redeploy." → `diag.py elfwrite` proved kernel ≥6.5; switched off the NO_SQARRAY attempt (needs 6.6) to classic `sq_array`.
- "Why 0 bytes / no flag? Audit the ring writes." → don't zero `sq_ring_mask` (write tail at `RINGS+0x00`), use `IOSQE_IO_HARDLINK` (short read severs a soft link), and end the payload with `\n` (jail PTY: `fgets` needs a newline, not `shutdown`).