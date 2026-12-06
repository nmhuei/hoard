# ppp — Pwn

**Flag:** `SEKAI{du_bist_gut_genuggggggggggggg}`

## 1. Solve script

`writeup/submission/solve/chain_printf_leak.py` (Stage 1 — libc leak)
`writeup/submission/solve/direct_system_from_base.py` (Stage 2 — flag)

## 2. TL;DR (≤100 words)

`afc_list` wraps libimobiledevice's AFC client; the attacker controls the device end of the socket. `afc_receive_data()` allocates `entire_length` but reads only `this_length`, overflowing into adjacent tcache chunks and giving an arbitrary-GOT-write primitive. On a no-PIE binary with partial RELRO, we first patch `free@GOT` → `printf@PLT` (fixed address) and trigger a format-string stack dump to leak the remote libc base. A second connection patches `free@GOT` → `system`, plants `/readflag sekai ppp` at a known address, and `free_list()` reverse-order cleanup executes it.

## 3. Model + time

Winning attempt: **Codex (gpt-5.5), attempt-codex-04**. The exploit chain (tcache groom + GOT patch) was built and sandbox-verified across attempts codex-01 through codex-03; codex-04 added the `printf@PLT` leak stage and drove the complete chain against the live service. Rough wall-clock across all attempts: ~18 hours total; the final flag-capturing run was within the codex-04 session on 2026-06-28.

## 4. Steering / prompts

Human steering was required at one key juncture: after codex-03 exhausted all blind libc-base guesses (Rosetta/qemu/native-common/core-map, all dry), the operator appended a `## Dead ends` note to the challenge README directing codex-04 explicitly to find a single-connection libc leak primitive (CWE-457 / `printf@PLT` GOT swap) rather than continuing to guess. The exact direction: "the ONLY open task: find a primitive that LEAKS a libc/PIE address within one connection." Two reference pointers from `reference/pwn/` were also cited. Apart from that redirect, all exploit construction was autonomous.
