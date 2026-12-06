---
model: gpt-5.5
approach: local-source-driven race hammer: mdpdf writes known /tmp/output/_temp.html, percollate option injection evaluates it as Nunjucks template
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-03`.
- 2026-07-04: Re-read `solve/INBOX.md`; latest binding steer says no OSINT, use live code/service, prove RCE locally/source-driven, then fire. Prior attempts already disclosed `server.js`, `percollate`, `mdpdf`, and `/readflag.c`. New untried angle: finish the cross-converter shared-`/tmp` primitive with a fast race hammer instead of the prior slow-image holder that made mdpdf return 500.
- 2026-07-04: Wrote `race_hammer_mdpdf_template.py` and ran it in the sandbox. It created/reused a live instance and proved the cross-converter primitive: `markdown-pdf` writes attacker-controlled `/tmp/output/_temp.html`; injected `lite-pdf`/percollate option `--template=/tmp/output/_temp.html` evaluates that file with Nunjucks. Extracted PDFs showed `RACE_MARKER_49`, `RCE_PROBE_v20.20.2`, and then `/readflag give me the flag` output.
- 2026-07-04: Wrote `verify_race_solve.py` as the minimal reproducer. The reliable version reuses an already displayed instance URL when present, puts a short Chromium busy-loop in the mdpdf-generated HTML to widen the temp-file race, then uses `items.constructor.constructor(...)` in the Nunjucks template to call `process.binding('spawn_sync').spawn(...)`.
- 2026-07-04: Manual sandbox run of `verify_race_solve.py` printed `NHNC{Farewell, my friend, promise me you won't find another 0days next time._>>36a3c44362354dcfa812192f137fd0a6}`. The `verify_flag` nonce gate then reran the same script and returned `reproduced=true`, `confidence=high`, `nonce_roundtripped=true` for nonce `VERIFY-codex03-20260704-1524-36a3c443`.
