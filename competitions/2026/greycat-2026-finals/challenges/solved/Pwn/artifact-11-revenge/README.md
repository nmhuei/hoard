# artifact-11-revenge  ·  Pwn · 744 pts

## Challenge

**Remote:** `nc challs.nusgreyhats.org 31267`

Were you paying attention in class?

Note: if your flag starts with `grey{c` it is a fake flag.

## Handout

- `dist-artifact-11-revenge.zip`

## Analysis

- Codex attempt `solve/attempt-codex-01/solve.py` self-verified `grey{bu+_t34ch3r_th15_w45_n0+_c0v3r3d_1n_cl455_acdf9c0db3fa012e}` with nonce `REMOTE-codex-artifact11-final-2` in `solve/attempt-codex-01/verify_remote_final.txt`.
- Bug: a leading-space input becomes NUL in `change_first_character()`, then `change_last_character()` decrements `s[-1]`; using this on later slots turns previous terminators into `0xf0`, bridging heap slots into one long string.
- Exploit: the bridged string passes the memo check and makes `correct()` overflow its stack output buffer; the payload preserves the loop locals and returns to `win+8` (`0x401891`) for a stable shell, then reads `/home/ctf/flag.txt`.
