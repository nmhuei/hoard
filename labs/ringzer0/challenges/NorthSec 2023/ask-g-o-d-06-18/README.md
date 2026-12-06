# Ask G.O.D (06/18)  ·  1 point  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **1** point · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/364) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[ ,~a(s"f?@]]]]--#);/*$\]]%^'a'+'a'["] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10364

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `worker` can connect to MSSQL database `god` and execute the stored procedures. The procedure name in the prompt is bracket-escaped; the actual object name from `sys.objects` is ` ,~a(s"f?@]]--#);/*$\]%^'a'+'a'["`.
- `sys.sql_modules` shows the target procedure body selects `flag` from `flags` where `id = 6`; `solve/attempt-codex-01/solve.py` discovers the procedure by metadata, bracket-escapes the real object name, and executes it.
- Candidate reproduced from fresh sandbox runs with nonces: `FLAG-364dd377347cb707994174bd5384a7b2`.
