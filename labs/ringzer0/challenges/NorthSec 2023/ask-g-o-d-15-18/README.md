# Ask G.O.D (15/18)  ·  1 point  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **1** point · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/373) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[GetOut] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10373

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 connected to the MSSQL service as `worker`, enumerated visible metadata, and found `god.dbo.GetOut` takes one `@fragout varchar(max) OUTPUT` parameter.
- Calling `DECLARE @x varchar(max); EXEC god.dbo.GetOut @fragout=@x OUTPUT; SELECT @x;` returns `FLAG-c5ff13d2b4fb44a7fb7cd3511653392f`.

## Dead ends
- Direct table reads from `god.dbo.Accounts` and `god.dbo.Gibberish` are denied for `worker`; they are unnecessary for this challenge.
