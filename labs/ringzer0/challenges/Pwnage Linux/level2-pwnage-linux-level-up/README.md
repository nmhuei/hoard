# Level2 Pwnage Linux Level Up  ·  2 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **2** points · author **P-Y Feat Martin Dube**. [Challenge page](https://ringzer0ctf.com/challenges/81) (login required).

> User: level2 Password is the level1 flag ssh level2@challenges.ringzer0ctf.com -p 10080

Connect / go to:
- https://ringzer0ctf.com/ssh://level2@challenges.ringzer0ctf.com:10080

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- attempt-codex-01: Level2 credential was recovered from the Level1 ladder as `TJyK9lJwZrgqc8nIIF6o`; `/levels/level2.c` authenticates `nobody` / `Ksdkjkk32avsh`, then overreads `command[64]` with `fgets(..., 128, ...)`.
- attempt-codex-01: Overflowing the command input by 96 bytes changes `user` to `root`, reaches the privileged branch, and executes a temporary `0755` script as effective level3 to read `/home/level3/.pass`.
- attempt-codex-01: Fresh sandbox verification with nonce `codex-l2-verify-1783009300` reproduced candidate token `b130hOOfGftXUfmRZlgD`.

## Dead ends
- attempt-codex-01: Temp script mode `0700` reached `Good job!` but produced no output because the process had already switched to effective level3 and could not execute a level2-owned private script; mode `0755` fixed it.
