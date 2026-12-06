---
model: gpt-5.5
approach: MSSQL stored-procedure enumeration via supplied worker credentials
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.
- Challenge has no handout; file/stego/carving lanes do not fit. Real surface is the remote MSSQL service and stored procedure `[god].[dbo].[GetWorkerProperty]`.
- `mssql_probe.py` connected to `challenges.ringzer0ctf.com:10374` as `worker` and showed database `god`, procedure `dbo.GetWorkerProperty(@workername varchar(150))`, and other maintenance procedures.
- Direct table reads on `dbo.Accounts` and `dbo.Gibberish` were denied, so the useful lane was executable stored procedure/XQuery injection rather than direct SELECT.
- `mssql_proc_call.py` showed `dbo.GetOut` returns `FLAG-c5ff13d2b4fb44a7fb7cd3511653392f`, but `SUBMIT-QUEUE.md` already associated that value with Ask G.O.D (15/18), so it was rejected as a neighboring challenge leak.
- `mssql_deep_enum.py` showed `VIEW DEFINITION` on `dbo.GetWorkerProperty`. Its body loads flag id 16 into SQL variable `@flag`, filters only single quotes from `@workername`, then concatenates `@workername` into an XML `.query('//worker[@name = "..."]')` expression.
- `mssql_xquery_inject.py` used double-quote XQuery injection payload `"]/child::node(), <flag>{sql:variable("@flag")}</flag>, //worker[@name="` to return `<flag>FLAG-ba747938ef0e73e64c19eaf91e84f998</flag>`.
- Reproduced with `solve.py` in a fresh sandbox container using nonce `codex-1783020551-14694`; output contained both the nonce and `FLAG-ba747938ef0e73e64c19eaf91e84f998`.
