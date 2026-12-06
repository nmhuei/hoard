# Ask G.O.D (08/18)  ·  3 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **3** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/366) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[substitution] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10366

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `god.dbo.substitution(@query)` creates temp table `#UmRYqEjd9ylygA(flag)` from `flags where id = 8`, rewrites words through `SubstitutionTable`, then executes the rewritten SQL.
- Useful recovered substitutions: `ROLLBACK -> SELECT`, `PRESERVE -> FROM`, and `ASK -> OFFK`. Payload `ROLLBACK flag PRESERVE #UmRYqEjd9ylygA -- ASK` becomes `SELECT flag FROM #UmRYqEjd9ylygA -- OFFK`.
- Codex attempt `solve/attempt-codex-01/solve_substitution.py` reproduced candidate `FLAG-74fceee40e8f1f614ba5d7f174510ac3` with a fresh nonce gate; queued for human-only RingZer0 submission.

## Dead ends
- Trying to execute dynamic SQL with literal `EXEC(...)` fails because `EXEC` is also rewritten, producing a syntax error near `EXCEPTION`.
