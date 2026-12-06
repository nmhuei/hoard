# CPP-BBQ — Pwn

**Flag:** `grey{migrating_to_rust_soon_8bc766f8436fb0db}`

## 1. Solve script

`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag).

## 2. TL;DR (≤100 words)

`RingBuffer::emplace` calls placement-new over live slots without destructing the old object, silently skipping a `shared_ptr` decrement per overwrite. Queueing $\sum_{k=2}^{31} 2^k = 2^{32}-4$ battle rewards wraps the Potion's control-block strong count from 2 to `0xFFFFFFFE`; a final $2^1$ batch drives it to 0, freeing the chunk while `player.inventory[1]` still holds the pointer (UAF). A grooming rename transiently reclaims the freed chunk, plants a fake `Item` with `win` (`0x402476`) as the vtable pointer, and `inspect 1` dispatches through it to run `cat flag.txt`.

## 3. Model + time

GPT-5 Codex — third attempt (`solve/attempt-codex-03/`). Estimated wall-clock: ~11 minutes for the remote run alone (queueing $2^{32}-4$ rewards); total solve session estimated ~2–4 hours autonomous across three attempts (attempts 1–2 established the bug and exploit structure; attempt 3 landed remotely).

## 4. Steering / prompts

Primarily autonomous Codex solve via the `solve-wave` harness. Human involvement was limited to: (1) providing a fresh team token after the remote instancer rejected an expired one between attempts, and (2) confirming the flag on CTFd after the candidate was captured.
