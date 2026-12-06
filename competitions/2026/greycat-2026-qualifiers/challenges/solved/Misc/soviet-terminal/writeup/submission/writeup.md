# An old soviet terminal  (Misc — 744)

**Flag:** `grey{Th3_w4l1S_h4v3_E4r5}`

## 1. Solve script
- `solve_run.py` — continuous driver: hardcodes the `grey{...}` framing, oracles inner positions one-per-submission with up to 400 retries, logs progress.
- `solve_menu.py` — themed-REPL protocol (menu option `[4]`, `EOF`-terminated source, parse `Message:`) plus `build_code()`/`submit_body()`.
- `code_min.tmpl` — the load-bearing minified Troupe retriever (~370B, under the 600B cap) that performs the confused-deputy oracle loop.

## 2. TL;DR — vulnerability & solution
The server is a Troupe IFC actor program holding a TOPSECRET flag. `analysisService` answers `compare` with a TOPSECRET boolean; branching on it would raise our blocking-level (`bl`) and break any declassify. Key insight: `receive` taints `bl` only to message *presence*, not payload — so we hold the secret boolean at `bl=BOT`. `logService` is a confused deputy: it blindly `declassify(content, authority, {})` on any value with its own clean `bl`. We forward the secret boolean through it, get a PUBLIC boolean back, then branch safely. Linear-search each char; one position per submission to beat the 2.5s self-destruct timer.

## 3. Model & time
Solved with **Claude Opus** — ~2 hours total (the live oracle sweep itself was ~6 minutes).

## 4. Steering / prompts (chain-of-thought)
- "Read `receiver.trp` carefully — what does each service do with `bl`, and which one declassifies without ever branching on its input?" (surfaced `logService` as the confused deputy).
- "The naive `if secret then ...` must be raising `bl`. Confirm against Troupe's own negative test `declassify_with_block01.trp` — branch on secret → block-check fails." (validated why direct branching dies).
- "Does `receive` taint to the payload label or just presence? If only presence, we can hold the TOPSECRET boolean at BOT and route it through logService." (the unlocking insight).
- "`printString` is blocked and submissions cap at 600 bytes — minify the retriever and only return the public string." (forced `code_min.tmpl`).
- "Receiver self-destructs at 2.5s and is flaky — solve one position per submission and retry hard; expand the charset when positions 5/13/20 return `?` (uppercase T/S/E)."
