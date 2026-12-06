# Ask G.O.D (12/18)  ·  2 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **2** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/370) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[ExecuteMeIfYouCan] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10370

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `worker` can view procedure definitions but cannot directly execute `[dbo].[ExecuteMeIfYouCan]` or select from `flags`.
- `worker` has `IMPERSONATE` on database principal `coworker`; after `EXECUTE AS USER='coworker'`, `EXEC dbo.ExecuteMeIfYouCan` returns `FLAG-faca8aed5c879ade89caf5d1d14807ea`.

## Dead ends
- Direct `EXEC dbo.ExecuteMeIfYouCan` as `worker` fails with execute permission denied.
- `EXECUTE AS USER='dbo'` and `EXECUTE AS USER='guest'` are denied; the impersonation grant is specifically for `coworker`.
