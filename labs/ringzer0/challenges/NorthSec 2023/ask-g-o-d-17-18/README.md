# Ask G.O.D (17/18)  ·  2 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **2** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/375) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[GetWorkerProperty] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10375

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 exploited the provided MSSQL stored procedure by injecting double-quote-only XQuery predicates into `GetWorkerProperty`; the procedure blocks single quotes but exposes `sql:variable("@flag")` and `sql:column("w.flag")` through boolean results.
- Recovered id16 `FLAG-ba747938ef0e73e64c19eaf91e84f998` and id17 `FLAG-31e48304b8ba70588a932785bc14d4a2`; for `Ask G.O.D (17/18)`, the queued candidate is the id17 flag.

## Dead ends
- Direct element-constructor XQuery payloads like `<flag>{ sql:variable("@flag") }</flag>` were rejected by SQL Server's parser inside the path expression, so extraction used boolean predicates instead.
