# Red Flag  (Web — 940)

**Flag:** `grey{f0und_th3_r34l_fl4g_1n_th3_s34_0f_r3d_fl4g5_251f7d0d033afee8_ea785e5a-4114-4001-9bd9-a68232bdebb0}`

## 1. Solve script
- `exploit.py` — one-shot chain: mints an admin JWT on a local helper, reuses it cross-instance, uploads the newline-traversal payload to overwrite `/usr/bin/bash`, triggers the PDF-export `exec` for RCE, then reads the exfil via the download traversal.
- `godis.py` — standalone gopclntab resolver + capstone disassembler + xref searcher used to map routes, deobfuscate the upload sanitizer regex, and prove no directory-listing primitive exists.

## 2. TL;DR — vulnerability & solution
The flag sits in a random-named `/flag-<hex>.txt`; the trap is hunting that name when no listing primitive exists. Real chain: (A) static baked-default `JWT_SECRET` lets an admin token minted on a local helper validate cross-instance; (B) the upload sanitizer `^.*/` is RE2 newline-blind, so a `filename` beginning `A\n../../...` survives traversal and `os.Create` (O_TRUNC keeps mode) overwrites the appuser-owned, 0755 decoy `/usr/bin/bash` with our script; (C) admin PDF export runs `exec.Command("bash",...)` = RCE, which globs `cat /flag-*.txt`; (D) download path-traversal exfils it.

## 3. Model & time
Solved with **Claude Opus** — ~1.5 hours total.

## 4. Steering / prompts (chain-of-thought)
- "The flag filename is randomized and there's no obvious listing route — before burning more time, prove whether any listing primitive even exists in the binary." (Drove the `godis.py` xref pass: zero callers of `ReadDir`/`Glob`/`Walk` → stop hunting the name.)
- "If we can't list, pivot to code-exec — a shell glob (`cat /flag-*.txt`) runs the listing for us; we never need the name."
- "All the loud paths (debug endpoints, `/proc/1/environ`, SSTI, SQLi, password-reset) keep dead-ending — treat them as the named red herrings and rule each out conclusively, don't loop."
- "That decoy `/usr/bin/bash` is appuser-owned and 0755 — why is it writable? If we can overwrite it, the export's `exec('bash')` becomes our RCE."
- "The sanitizer is Go RE2 — `.` doesn't match `\n` and `^` is start-of-text only. Lead the filename with a newline so `^.*/` matches nothing and `../` survives."
- "Remote admin login is impossible, but the compose only sets FLAG — mint the token on a local instance and reuse it; same baked JWT secret means it validates."