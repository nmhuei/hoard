# Ask G.O.D (05/18)  ·  3 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **3** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/363) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[createTempTable] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10363

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 connected to the `god` MSSQL database and found `dbo.createTempTable` is executable/viewable. Definition copies `flags.id = 5` into global temp table `##temp`, then immediately drops it.
- Race exploit: loop `EXEC dbo.createTempTable` while concurrent readers query `tempdb..##temp WITH (holdlock, tablockx)`. This catches the global temp table before the drop.
- Candidate flag reproduced with nonce gate: `FLAG-21decc72727e2bc0d910b860c83389c2`.

## Dead ends
- Initial recon connected to `master`; the target procedure only appears after connecting with database context `god`.
