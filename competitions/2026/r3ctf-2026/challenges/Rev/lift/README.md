# lift  ·  Rev

## Challenge

_ret2shell challenge id `8` · game 1 · score 1000 (initial 1000, decay 30, min 100)_
_Category inferred (R3CTF does not disclose categories) — organiser label unknown; discipline set at solve time._

### lift

Disclaimer: No barbells were harmed or required in the solving of this challenge.

## Handout

`chall` — stripped x86-64 PIE ELF (run only in sandbox).

## Analysis

- Codex attempt 01 found main at `0x216a3e`; accepted shape is exactly `R3CTF{` + 32 payload bytes + `}`. Main copies the 32-byte inner payload and calls the lifted validator at `0x20c195`.
- The validator is a generated closure graph with tagged function pointers; primitive `0x216933` reads `payload[index & 31]`. QEMU tracing showed it reads indices `0..31` exactly once before the later computation.

## Dead ends

- Main-level angr was not useful because libc `fgets`/`strlen` modeling left stack input unconstrained; direct-validator angr and primitive-hooked angr did not converge within this attempt window.
- Full-length wrong payloads can segfault inside the lifted evaluator instead of printing `Fail...`, so final-output black-box brute force is not a reliable oracle.

- **[re-released 2026-07-04]** organiser pulled lift to fix a bugged binary, then re-released a CHANGED `chall` (new sha `203b8779…`). Prior angr `NO_SOLUTION`s were against the broken binary; stale attempt wiped — solve fresh.
