# Ask G.O.D (14/18)  ·  2 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **2** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/372) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[SlowlyButSherly] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10372

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 inspected `god.dbo.SlowlyButSherly`: it takes `@x varchar(38)` and returns 1 iff the real `flags.id = 14` value starts with `@x`. `solve/attempt-codex-01/solve.py` enumerates the flag via that prefix oracle and verifies the exact length by checking all one-character extensions fail.
- Candidate flag self-reproduced with a fresh nonce gate: `FLAG-60AFeA2546b225918b68424cbFc80Ae5`.
