---
model: gpt-5.5
approach: MSSQL metadata and stored procedure behavior recon using worker credentials
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.

- Challenge is self-contained remote MSSQL: `challenges.ringzer0ctf.com:10366`, user `worker`, password `NorthSec2023!`, target stored procedure `[god].[dbo].[substitution]`.
- Comp flag format is `FLAG-...`; RingZer0 submission is human-only/candidate queue.
- `mssql_recon.py` enumerated `god.dbo.substitution` source. The procedure creates `#UmRYqEjd9ylygA(flag)` from `flags where id = 8`, rewrites the caller's query using `SubstitutionTable`, then `EXEC`s the rewritten query.
- `substitution_probe.py` showed keyword substitution behavior. Important mappings recovered by context:
  - `ROLLBACK -> SELECT`
  - `PRESERVE -> FROM`
  - `ASK -> OFFK`, useful only as a harmless comment trigger.
- Final payload: `ROLLBACK flag PRESERVE #UmRYqEjd9ylygA -- ASK`, which rewrites to `SELECT flag FROM #UmRYqEjd9ylygA -- OFFK`.
- Final script: `solve_substitution.py`.
- Clean rerun inside sandbox printed `NONCE=codex-clean-002` and `FLAG=FLAG-74fceee40e8f1f614ba5d7f174510ac3`.
- `verify_flag` fresh run reproduced the candidate with nonce `VERIFY-codex-askgod-20260703-001` (`reproduced: true`, `flag_in_output: true`, `nonce_roundtripped: true`, `rc: 0`). Its generic event-format heuristic reported low confidence because it expected `SEKAI{...}`, but this competition's README states RingZer0 flags use `FLAG-...`; I reported this as high-confidence for the comp.
- `report-progress --flag` wrote the candidate to `meta.yml`/`STATUS.md`, and `genqueue.py` regenerated `SUBMIT-QUEUE.md` for human-only RingZer0 submission.
