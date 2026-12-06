# Ask G.O.D (16/18)  ·  2 points  ·  NorthSec 2023

## Challenge
RingZer0 practice challenge — **NorthSec 2023**, worth **2** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/374) (login required).

> AskG.O.D. main features down. Some procedures must be kept in place during maintenance. Stored Procedure [god].[dbo].[GetWorkerProperty] Use any MSSQL client to connect with the credentials: Host: challenges.ringzer0ctf.com User: worker Password: NorthSec2023! Port: 10374

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 connected to the supplied MSSQL service and enumerated procedures in database `god`.
- `dbo.GetWorkerProperty(@workername varchar(150))` was present, but direct names and simple SQLi probes returned no property. Direct reads of `dbo.Accounts`/`dbo.Gibberish` were denied.
- `VIEW DEFINITION` was granted on `dbo.GetWorkerProperty`. The procedure loads flag id 16 into SQL variable `@flag`, blocks only single quotes in `@workername`, then concatenates the value into an XML `.query('//worker[@name = "..."]')` expression.
- Double-quote XQuery injection with `"]/child::node(), <flag>{sql:variable("@flag")}</flag>, //worker[@name="` returned `FLAG-ba747938ef0e73e64c19eaf91e84f998`.
- `dbo.GetOut @fragout OUTPUT` returned `FLAG-c5ff13d2b4fb44a7fb7cd3511653392f`, but that matched Ask G.O.D (15/18) in the submit queue, so it was a neighboring challenge leak and not the 16/18 flag.
- Reproduction: run `solve/attempt-codex-01/solve.py --nonce <nonce>` in the sandbox after installing `pymssql`; it reconnects to `GetWorkerProperty` and prints the nonce plus the 16/18 flag.
