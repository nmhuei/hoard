# Level1 Pwnage Linux Level Up  ·  1 point  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **1** point · author **P-Y Feat Martin Dube**. [Challenge page](https://ringzer0ctf.com/challenges/80) (login required).

> User: level1 Password: level1 ssh level1@challenges.ringzer0ctf.com -p 10080

Connect / go to:
- https://ringzer0ctf.com/ssh://level1@challenges.ringzer0ctf.com:10080

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: `/levels/level1` is a 32-bit setuid `level2:level1` binary with `strcpy(argv[1])`; saved EIP offset is `1036`.
- Remote ASLR is disabled. Ret2libc with `system=0xb7e24040`, `exit=0xb7e16990`, and `XCMD` at `0xbffffe74` reads `/home/level2/.pass`.
- Repro script: `solve/attempt-codex-01/solve_level1.py`; verified candidate answer `TJyK9lJwZrgqc8nIIF6o`.

## Dead ends
- Direct stack shellcode/NOP sled did not land reliably; ret2libc was the successful route.
