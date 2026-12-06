---
model: gpt-5.5
approach: MSSQL stored-procedure recon and privilege/context abuse
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.
- Challenge is self-contained remote MSSQL: `challenges.ringzer0ctf.com:10363`, user `worker`, password `NorthSec2023!`.
- Comp flag format is `FLAG-...`; submission is human-only.
- `recon_mssql.py` showed the default database is `master`; switching to `god` revealed `dbo.createTempTable`.
- `dump_defs.py` showed the target procedure:
  `SELECT flag INTO ##temp FROM flags WHERE id = 5; DROP TABLE ##temp`.
- Exploit angle: repeatedly execute `dbo.createTempTable` while concurrent readers poll `tempdb..##temp` with `holdlock, tablockx`, catching the global temp table before the immediate drop.
- `race_temp_flag.py` caught `FLAG-21decc72727e2bc0d910b860c83389c2`.
- `verify_flag` nonce gate reran the saved race script fresh and reproduced the same flag with nonce `VERIFY-askgod-20260703-001`; output sha256 `ecaf4b40bfe77c39db14c025e86d572cfe8cb4169496b325cf31a26d9f1fc5c7`.
- Verifier caveat: returned low confidence only because its format heuristic expected `SEKAI{...}`; this comp's README says RingZer0 flags are `FLAG-...`, and the reproduced candidate matches that.
