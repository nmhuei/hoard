---
model: gpt-5.5
approach: sandboxed unpack/static reverse of heap allocator handout
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.
- 2026-07-03: Started fresh T1 reverse-engineering lane. Challenge has one zip handout and no prior attempt notes. RingZer0 flag format from comp README is `FLAG-...`; submission is human-only.
- 2026-07-03: `recon_unpack.sh` ran in sandbox. Handout extracts one ELF64 x86-64 dynamically linked executable, `IntelligentSoftware`, not stripped, with strings/symbols including `malloc`, `free`, and `get_flag`.
- 2026-07-03: Sandbox wrapper detail: this local `sandbox/box` expects command directly after the directory; using a `--` separator failed before challenge execution.
- 2026-07-03: `static_inspect.sh` ran in sandbox. Binary is non-PIE, partial RELRO, canary/NX, not stripped. `main` prints string at `0x6010a0`, then calls `get_flag`. `get_flag` only mallocs 0x400, frees it, and prints the decoy `Heap is working perfectly! No Flag then`. No stdin dependence in smoke tests.
- 2026-07-03: Constructor lane landed. Hidden function `__libc_csu_ctor` at `0x4005b0` is present as the second `.init_array` entry and normally returns unless `al == 0xcc` at `0x4005d6`. Forcing the branch at `0x4005d8` into the hidden path makes the constructor overwrite the banner with `FLAG-...`.
- 2026-07-03: `solve_heap_allocator.py` patches a copy of the ELF at file offset `0x5d8` (`74 15` -> `eb 15`), runs it in the sandbox, and extracts `FLAG-Allocating`.
- 2026-07-03: `verify_flag` nonce gate reproduced `FLAG-Allocating` with nonce `VERIFY-heap-allocator-codex-01-20260703-001`; `reproduced=true`, nonce round-tripped. Tool caveat said format mismatch because its heuristic expected `SEKAI{...}`, but RingZer0 comp README flag format is `FLAG-...`.
