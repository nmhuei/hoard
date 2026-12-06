---
model: GPT-5 Codex
approach: audit packaged login-service source for auth bypass and replay remotely
outcome: flag
phase: done
confidence: high
---

## Notes

- Iteration 1: `solve/INBOX.md` absent/empty. No governor jobs submitted yet.
- `recon_inventory.sh` extracted handout inside attempt. Handout is an amd64-ish Linux service bundle with `share/chal`, `run.sh`, Docker/xinetd/socat wrappers, and a local dummy `flag.txt` copied to `/flag.txt`.
- Sandbox note: correct wrapper syntax here is `sandbox/box <challenge-dir> <cmd...>`; my first `--` invocation failed before running anything.
- `dump_functions.sh` mapped handlers:
  - register: first free slot in global table at `0x4060`, `malloc(0x48)`, zeroes 0x48, opens `/dev/null` append into `user+0x40`, reads 0x40 bytes username.
  - show: asks slot, `printf(user)` then newline then `write(1, user, 0x48)`.
  - login: `fwrite("login\n", 1, 6, *(user+0x40))`, flush, prints `welcome!`.
  - update: asks slot, reads `0x200` into the 0x48 user allocation.
  - delete: `fclose(*(user+0x40))`, `free(user)`, clears slot.
- Primary vuln surface: direct format string plus 0x200 heap overflow over the embedded `FILE*` and neighbor chunks. Next angle is format-string offset/leak calibration.
- Format-string leak calibration:
  - `%7$p` leaks PIE+`0x209c`.
  - `%11$p` leaks libc+`0x27741`.
  - The raw `show` write leaks the live heap `FILE*` at user offset `0x40`; the user chunk is `FILE* - 0x50`.
- `exploit_fsop.py` final chain:
  1. register `LEAK.%7$p.%11$p.END`;
  2. `show(0)` parses PIE/libc/heap;
  3. `update(0)` writes 0x200 bytes, preserving the stored `FILE*` and FILE chunk size, then overwriting the real `/dev/null` `FILE` with a modern `_IO_wfile_jumps` FSOP payload;
  4. menu `6` triggers `exit()` / flush-all, which calls `system("  sh")`;
  5. script sends `cat /flag.txt`.
- Local sandbox reproduction with copied Arch loader/libc spawned a shell; local `/flag.txt` was absent, proving command execution without relying on the remote flag.
- Remote run produced `NHNC{0x67676767676767676767676767676767676767676767676767676767676767676767676767676767676767676767676767676767_sixseven!!!}`.
- Nonce-gated verification via `verify_flag` reproduced the same flag with nonce `VERIFY-67LOGIN-CODEX-20260704-001`, `confidence=high`, `format_ok=true`, `provenance=computed`, output SHA-256 `c8aa0a1b7fd210dee756eb2b0f0800dcd4975aa849e6105da59fa7bc5b2214cd`.
- Candidate flag length: 124 characters.
