# Houston, we have a problem — Pwn — 300 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{wH@t_G0e3_uP_M8st_c0me_dOw4}`

## 1. Solve script

`solve/solve.py` — connects to the remote, leaks PIE base + stack anchor via two `%p` format directives read back through the FITS Print-logs channel, then overwrites `write_log`'s saved return address with `emergency_orbit_realignment` and its `distance` argument with `1` using byte-wise `%hhn` writes. Flag arrives when `write_log` returns.

## 2. TL;DR — vuln + how to solve (≤100 words)

`write_log()` calls `fprintf(file, user_string)` — user string is the format argument, giving a format string vulnerability. `%2$p` leaks the PIE base; `%329$p` leaks `main`'s saved `ebp` (stack anchor). From the anchor, compute `write_log`'s saved return address slot and the adjacent `distance` argument slot. A second format string sends 8 target byte-addresses at buffer start then `%hhn` directives to overwrite both slots: saved EIP → `emergency_orbit_realignment`, `distance` → `1`. On return, the binary reads and prints `flag.txt`.

## 3. Model used + how long it took

Model: Claude Sonnet 4.6. Time: ~1 session (multiple intermediate scripts to sweep stack args, confirm offsets, and validate the write chain before firing remotely).

## 4. Steering / particular prompts (chain of thought)

Key steps in the reasoning: (1) identify `fprintf(file, log)` as format string without a literal — confirmed `%n` works (no FORTIFY). (2) Note the FITS file is re-read by `Print logs` — exploit the read-back channel for `%p` leaks without needing stdout. (3) Sweep `%K$p` for $K = 1 \ldots 350$ to find the stack arg that holds a known code pointer (arg 2, PIE+offset) and one that holds a reliable stack anchor (arg 329 = `main`'s saved `ebp`). (4) Use the anchor minus a fixed offset (`0x6c`) to locate `write_log`'s saved return address at runtime — avoids relying on a static stack layout. (5) Manual byte-wise `%hhn` payload: sort 8 target bytes by value, pad with `%Nc` to advance the printed count, emit `%K$hhn` — avoids pwntools `fmtstr_payload` size blowup. (6) Verify no space bytes in the address block (menu input stops at `0x20`).
