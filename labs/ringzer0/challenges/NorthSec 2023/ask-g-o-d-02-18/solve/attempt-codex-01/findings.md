---
model: gpt-5.5
approach: MSSQL stored-procedure introspection and UnionSQLi parameter probing
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.
- Challenge has no handout; actual lane is remote MSSQL service from the README, not file/stego.
- Initial target: connect as `worker` to `challenges.ringzer0ctf.com:10360`, inspect callable metadata for `[god].[dbo].[UnionSQLi]`, then probe parameters/results.
- `mssql_recon.py` result: sandbox has no MSSQL driver by default; installed `pymssql` inside one ephemeral sandbox run. Procedure metadata: `[dbo].[UnionSQLi]` has `@username varchar(150), @password varchar(50)`. Sibling procs: `BooleanSQLi`, `ErrorSQLi`.
- `probe_unionsqli.py` result: SQLi is in `@username`; payload `"' OR 1=1--"` returns `(1, 'pleb_username', 'pleb')`. UNION requires exactly 3 columns; first column is int-compatible, next two are varchar-compatible, e.g. `"' UNION SELECT NULL,NULL,NULL--"` works and `"' UNION SELECT 'A','B','C'--"` fails converting first column to int.
- `deep_probe.py` result: `OBJECT_DEFINITION(OBJECT_ID('dbo.UnionSQLi'))` is readable. The procedure builds a dynamic batch that creates a per-call flag table from metadata, inserts `flags.id = 2`, then appends the vulnerable auth query.
- `compact_extract.py`/manual probes found the dynamic flag table is a local temp table visible in `tempdb.sys.tables`: short name `#6vfJLM7JQuh2FPcT`, column `qg4fxXEPeWL6zKbX`.
- Final reusable extractor: `solve.py`. Fresh sandbox verification run emitted nonce `codex-verify-1783000187-4308` and `FLAG-572c8b37062f19bab8327a312b83a936` in the same rendered output.
- Candidate reported with high confidence via `report-progress --flag`; RingZer0 browser submission still needs the operator/browser-auto path to confirm platform correctness.
