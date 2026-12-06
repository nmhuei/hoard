# SysAdmin Part 2  ·  1 point  ·  SysAdmin Linux

## Challenge
RingZer0 practice challenge — **SysAdmin Linux**, worth **1** point · author **Cedrick Feat Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/148) (login required).

> Find architect password User: morpheus Password: VNZDDLq2x9qXCzVdABbR1HOtz ssh challenges.ringzer0ctf.com port 10148

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10148

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: SSH as `morpheus`, then inspect world-readable `/backup` tar files. `c074fa6ec17bb35e168366c43cf4cd19` contains `/home/oracle/.ssh/id_rsa`; that key logs in as `oracle`.
- `oracle:/home/oracle/flag.txt` is base64 and decodes to candidate `FLAG-d325e738fa7d87d4f5607c302b37db20`. Reproduced by `solve/attempt-codex-01/solve.py` against the live SSH service with nonce `f327108249eac04582c9882e`.

## Dead ends
- Direct reads of `/home/architect/*` as `morpheus` and `oracle` fail due to home directory mode `700`.
- Several standard binaries on the remote host return `Permission denied` for challenge users; shell builtins, `scp`, and selected read-only commands were enough.
