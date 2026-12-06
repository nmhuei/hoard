# 67 login system  ·  Auron · 500 pts

## Challenge

**Remote:** `nc txg.chal2.teagod.tech 16767`

Can u login me?

## Handout

- `chal.zip`

## Analysis

- Codex attempt 01 solved with a native pwn chain. `share/chal` has four heap user slots. `register` allocates `0x48`, opens `/dev/null` into `user+0x40`, and reads `0x40`; `show` calls `printf(user)` then raw-writes `0x48`; `update` reads `0x200` into the same allocation, overflowing into the adjacent real `FILE` object.
- Exploit leaks PIE with `%7$p`, libc with `%11$p`, and the heap `FILE*` from the raw `show` output, then overwrites the live `/dev/null` `FILE` with an `_IO_wfile_jumps` FSOP payload. Menu `6` triggers `exit()`/flush-all and reaches `system("  sh")`; `cat /flag.txt` returns the flag.

## Dead ends

- Direct local execution in the toolbox failed because the binary requires Arch glibc `GLIBC_2.38`; running through the copied Arch loader/libc inside `sandbox/box` fixed local reproduction.
- A tcache-poisoning route was not viable from slot 0: the `0x200` overflow reaches the current slot's `FILE` object but not the next user chunk.
