# Ask G.O.D (02/18)  ·  1 point  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **1** point · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/360) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[UnionSQLi] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10360

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Attempt `attempt-codex-01`: connected to the MSSQL service and inspected `dbo.UnionSQLi`. The procedure is vulnerable in `@username`; 3-column `UNION SELECT` works with an int-compatible first column and string second/third columns.
- `OBJECT_DEFINITION` revealed the procedure creates a local temp flag table before the injectable SELECT. The temp table is visible through `tempdb.sys.tables`; for this deployment the short name is `#6vfJLM7JQuh2FPcT` and the flag column is `qg4fxXEPeWL6zKbX`.
- Repro script: `solve/attempt-codex-01/solve.py`, run inside `sandbox/box`, installs `pymssql` in the ephemeral container and extracts the flag through `UNION SELECT 0,<col>,<col> FROM <temp-table>`.
