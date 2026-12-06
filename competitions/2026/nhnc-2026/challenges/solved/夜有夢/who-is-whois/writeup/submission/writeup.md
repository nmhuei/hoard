# Who is Whois？ — 夜有夢

**Flag:** `NHNC{wH0is_t0_R3d1s_s5Rf_Tq9x_Z7mP_97a927514e434dca8c2511df79e92bba}`

## 1. Solve script
`writeup/submission/solve/solve.py` (curated — the exact script that captured the flag, from
`solve/attempt-codex-01/solve_request_attr.py`). This is an **instancer** challenge: the target
subdomain (`http://<uuid>.chal2.teagod.tech:8003`) is ephemeral, so point the script at a freshly
launched instance via `CHAL_BASE=http://<your-instance>.chal2.teagod.tech:8003 python3 solve.py`
(the hardcoded default is only the instance used at solve-time and will not persist).

## 2. TL;DR (≤100 words)

`/api/whois`'s input filter blocks shell metacharacters but allows spaces, so `domain=-h 127.0.0.1
-p 6379 <cmd>` makes the `whois` client itself talk to a local, unauthenticated Redis (SSRF via the
CLI's own flags). `CONFIG SET dir/dbfilename` + `SET` + `SAVE` writes an arbitrary Jinja template
file. `/render`'s SSTI jail only string-scans the template source for `_`/`globals`/`popen`/`read`/
`flag`, so the template instead pulls those attribute names from `request.args` at render time
(`request|attr(request.args.a)...`), reaching `os.popen('/flag').read()` and returning the flag.

## 3. Model + time
Codex (`gpt-5.5`) via `toolkit/solve-wave`, `solve/attempt-codex-01` — one attempt, autonomous, from
initial recon of the live instance through full chain construction to flag capture in a single
session (extensive probing artifacts under `solve/attempt-codex-01/*_probe*` document the
incremental discovery: whois-jail space gap → Redis SSRF → RDB-write primitive → template jail →
`attr()` indirection bypass).

## 4. Steering / prompts
None beyond the standard solve-loop prompt — autonomous discovery and exploitation. No handout was
provided; all recon was against the live per-team instance.
