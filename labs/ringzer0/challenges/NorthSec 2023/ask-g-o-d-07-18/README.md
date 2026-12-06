# Ask G.O.D (07/18)  ·  1 point  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **1** point · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/365) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[🏢 Corporation] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10365

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: MSSQL metadata allowed viewing `[dbo].[🏢 Corporation]`; it expects exact `@p = '🧑‍💼 I work for the corporation and I don''t question it.'` and then returns flag id 7. `solve.py` reproduces the candidate flag via that stored procedure.
