# Ask G.O.D (10/18)  ·  2 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **2** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/368) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[Authenticate] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10368

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved `god.dbo.Authenticate`: `worker` has `UPDATE` on `dbo.Accounts` but no `SELECT`; inside a transaction, update the account row to a nonce username/password, execute `Authenticate`, read flag id 10, then roll back.
- Candidate flag self-reproduced with nonce-gated reruns: `FLAG-dabcf9e2588e4f95bd3f91fbb22081e3`.
