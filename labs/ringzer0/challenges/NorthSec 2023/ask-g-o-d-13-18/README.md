# Ask G.O.D (13/18)  ·  1 point  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **1** point · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/371) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Function [god].[dbo].[StoredProcedure] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10371

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: direct MSSQL recon showed `[dbo].[StoredProcedure]` is actually a scalar function. `OBJECT_DEFINITION` reveals it returns `SELECT flag FROM flags WHERE id = 13`; `SELECT dbo.StoredProcedure()` yields the flag.

## Dead ends
- `EXEC [dbo].[StoredProcedure]` is the wrong call shape because the object is a function, not a stored procedure.
