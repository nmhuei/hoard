# C Jail 3  ·  3 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/230) (login required).

> User: level3 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10230

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10230

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: solved the prerequisite C jail chain to authenticate to level3. Level1 flag read works with normal `open/read/write`; level2 disables libc wrappers via `LD_PRELOAD`, but direct numeric `syscall(2/0/1)` recovers the level2 flag.
- Level3 additionally filters raw source substrings `asm,open,read,mmap,brk,sh,#,sys,\x`. Bypass: submit `sy\` newline `scall` so the raw filter misses contiguous `sys`, then C line splicing reconstructs `syscall` before compilation. Numeric syscalls open `/home/level3/flag.txt`, read it, and write it to stdout.

## Dead ends
- Direct shell commands are just treated as C source and do not execute.
- Level3 rejects plain `open/read`, plain `syscall`, `fopen`, and `system`; `dlsym` avoids the filter but fails to link in the jail build command.
