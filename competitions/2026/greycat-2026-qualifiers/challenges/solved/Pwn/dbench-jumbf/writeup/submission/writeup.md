# dbench_jumbf  (Pwn — 787)

**Flag:** `grey{jumb0_0v3rfl0w_1n_4_jumbf_b0x_6imryubogc09}`

## 1. Solve script

- `sploit.py` — full leak-relative exploit: primes tcache, leaks libc (unsorted-bin fd via XL+id desc hash-OOB) and heap (SSO `tbox_str_` pointer), tcache-poisons `_IO_list_all`, plants a House-of-Apple-2 fake FILE, triggers via `size 0` → `exit` → `system(" /bin/sh")` → reads `/flag.txt`.
- `jumbf.py` — JUMBF/JPEG byte-builder helpers (APP11 markers, box/UUID/toggle constructors) imported by `sploit.py`.

## 2. TL;DR — vulnerability & solution

The JUMBF parser allocates `new[Lbox]` (inner box length) but `memcpy`s `len-10` bytes (outer APP11 segment length). Both fields are attacker-controlled and never cross-checked, giving a fully-controlled linear heap overflow on every APP11 segment. A secondary OOB read prints 32 "hash" bytes verbatim as hex. Over one persistent connection: leak `main_arena` (unsorted fd) and heap (SSO string ptr), safe-link-poison a 0x30 tcache fd to overwrite `_IO_list_all` with a fake `_IO_FILE`, then send `size 0` so `exit → _IO_flush_all → _IO_wfile_overflow → system(" /bin/sh")`. ASLR-safe, no brute force.

## 3. Model & time

Solved with **Claude Opus** — roughly **2.5 hours** of active work.

## 4. Steering / prompts (chain-of-thought)

- "Source is a *modified* JUMBF reference implementation — diff the extraction loop against upstream and look for an alloc/copy size mismatch first." (Found `new[Lbox]` vs `memcpy(len-10)` immediately.)
- "Confirm the overflow under ASAN against the exact runtime glibc before writing any exploit — patchelf the local binary to glibc 2.41-12+deb13u2."
- "We need leaks without a write primitive yet — the desc-box hash is printed as hex; abuse the 32-byte OOB read for both libc (unsorted fd) and heap (SSO `jumd` string)."
- "Make every address leak-relative; no hardcoded ASLR addresses — remote must work first try."
- "Local works but remote leak fails — the base filter only accepts `0x7fff…`; widen it to any `0x7f…` page-aligned value." (Unblocked the live shell.)
- Protocol gotcha caught in testing: "Don't `sendline` the hex — the trailing `\n` is eaten as a zero-length size and the server exits early; `send()` raw hex."
