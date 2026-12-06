# Confused Component - Web — hsuan0223x

**Flag:** `NHNC{p4th_1s_n0t_4lw4ys_4_p4th_4c819750d12c4d1382373c6b26b00f62}`

## 1. Solve script
`writeup/submission/solve/solve.py` (curated — the minimal set that reproduces the flag). Requires
a live, freshly-spawned instance base URL passed as `argv[1]` (e.g. `python3 solve.py
http://chal3.teagod.tech:<port>`); the instancer at `http://chal3.teagod.tech:9000/` must first be
used to spawn that instance.

## 2. TL;DR (≤100 words)

The static-asset previewer and the component loader parse the same URL path differently: appending
matrix parameters (`;name=auth;handler=component`) to a static asset path (e.g.
`/assets/manual.css;name=auth;handler=component`) makes the previewer think it's serving a harmless
CSS file while the loader parses the `;`-params and loads the privileged `auth` WebAssembly
component instead. That response leaks the flag directly in an `X-Web-Flag` response header — no
need to reverse-engineer the WASM component's embedded "CCVM" bytecode VM, which was a decoy.

## 3. Model + time
Codex (`gpt-5.5`), single attempt (`attempt-codex-01`), roughly 35-40 minutes wall-clock. Most of
that time went into a rabbit hole reverse-engineering the leaked WASM component's custom bytecode
blob before the matrix-parameter/header-leak path was recognized and exploited directly.

## 4. Steering / prompts
None recorded — autonomous solve; the session self-corrected out of the CCVM rabbit hole via its own
"important correction" notes rather than external steering.
