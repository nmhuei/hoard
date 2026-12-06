# Level3 Pwnage Linux Level Up  ·  3 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **3** points · author **P-Y Feat Martin Dube**. [Challenge page](https://ringzer0ctf.com/challenges/82) (login required).

> User: level3 Password is the level2 flag ssh level3@challenges.ringzer0ctf.com -p 10080

Connect / go to:
- https://ringzer0ctf.com/ssh://level3@challenges.ringzer0ctf.com:10080

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: used local level1 candidate `TJyK9lJwZrgqc8nIIF6o` to reach level2, exploited `/levels/level2` command overflow (`command[64]`, `user` at `command+96`) to recover level3 password `b130hOOfGftXUfmRZlgD`.
- `/levels/level3.c` concatenates two 128-byte argv buffers into `buf[256]`; stable exploit is `argv1` length 125 with EIP offset 15 and `/bin/sh` shellcode in `argv2`.
- Repro script: `solve/attempt-codex-01/solve.py`; verified candidate answer `VHDY2pdYVyXi08kupbos` via nonce-gated rerun.

## Dead ends
- Direct ret2libc against `/levels/level3` was unnecessary and brittle because the overlapping `strcat` path crashes inside libc for many 128-byte length combinations; shellcode in `argv2` is the reliable route.
