# Mania — Pwn — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{hYp0M&nic_3xplO1taTio4}`

## 1. Solve script

`solve/solve.py` — pwntools script; run `python3 solve.py REMOTE` to get a shell, then `cat /app/flag.txt`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`imaginaryFriend` (72 B) and `realPerson` (72 B) share a tcache bin. After `ghost()` frees the `realPerson` chunk, `imagine()` reclaims it as an `imaginaryFriend`. Writing into `special_ability[24..26]` (offset 64–66 in the chunk) overwrites the stale `conversate` function pointer with the address of `idealConversation` (`system("/bin/sh")`). No PIE means the target address is a known constant — no leak needed. Calling `interact()` on the dangling `RF` pointer fires the shell.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~1 attempt, approximately 20 min.

## 4. Steering / particular prompts (chain of thought)

Identified no-PIE + partial RELRO → function pointer overwrite is the goal. Measured struct layouts in Ghidra: both structs pack to exactly 72 bytes → identical tcache bin. Traced the UAF: stale `RF` global survives `ghost()`. Mapped `imaginaryFriend.special_ability[24..31]` onto `realPerson.conversate` (offset 64). Noted `fgets` null-terminator constraint: supply exactly 3 address bytes so the NUL at offset 67 stays within the zero-extended pointer, avoiding field corruption or menu desync.
