# Ask G.O.D (03/18)  ·  2 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **2** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/361) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[ErrorSQLi] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10361

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: `ErrorSQLi` source is readable via `sys.sql_modules`. The proc denies direct reads of `flags`/`ErrorSQLiTable`, but concatenates `@username`/`@password` into a dynamic batch after creating a hidden temp flag table. Conversion-error payloads (`' AND 1=CONVERT(INT,(...))--`) leak dynamic-batch values without using blocked `union`, semicolon, or newlines.
- Winning path: leak generated flag column from `tempdb.sys.columns`, map its `object_id` to the temp table name with `OBJECT_NAME(object_id,2)`, then leak the temp table value via `CONVERT(INT,(SELECT TOP 1 [column] FROM [#short_table]))`.

## Dead ends
- Direct `SELECT flag FROM flags WHERE id=3` and direct `SELECT * FROM ErrorSQLiTable` fail with permission denied for user `worker`.
