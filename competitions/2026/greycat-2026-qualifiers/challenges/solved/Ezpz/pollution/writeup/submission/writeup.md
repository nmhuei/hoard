# Pollution — Ezpz — 183 pts

> **Submission Writeup** — the organiser hand-in ticket (short). Audience: the organisers.

**Flag:** `grey{Pr07otYp3_p01Lut1oN_i5_b4D_f0R_7He_3NV_46248f9f-f846-431d-86ac-9ed7dc0d1e7f}`

## 1. Solve script
See `solve/exploit.py` (curated — captures the flag end-to-end). Run:
```
python3 solve/exploit.py http://<host>/
```

## 2. TL;DR — vuln + how to solve (≤100 words)
The hand-rolled recursive `merge()` in `routes/user.js` has no `__proto__`/`constructor`
guard. The unauthenticated `POST /upload/users` (multipart field `upload-users`) runs
`merge(Object.assign({}, user), item)` on the update branch when `item` matches a seeded
user (e.g. `alice`). A payload `{"username":"alice","__proto__":{"userAutoCreateTemplate":"…"}}`
pollutes `Object.prototype.userAutoCreateTemplate` process-wide. On a failed login (unknown
user), `passport.js` reads that property and `eval()`s a template literal in module scope
where `require` is live → RCE. Payload `writeFileSync`s the flag into the `express.static`
avatar dir; then `GET /images/profileImages/pwn.txt` returns it.

## 3. Model used + how long it took
Model: Codex / GPT-5 (manual; local reproduction). Earlier triage + local end-to-end
verification by Claude Opus. Time: not recorded (live flag captured 2026-05-30, same day as
triage). CTFd credit was submitted by a teammate; the flag was also captured locally by Codex.

## 4. Steering / particular prompts (chain of thought)
Recon flagged Express 4 + multer + a hand-rolled recursive `merge` → "name → prototype
pollution" was the steering hypothesis from the README triage. The chain that mattered:
(1) spot `merge()` recurses into source keys with no `__proto__` filter; (2) note the sink
is only the **update** branch of `/upload/users`, so the payload must reuse a **seeded**
username (`alice`/`bob`/`carol`/`admin`) so the DB lookup matches and the merge runs;
(3) find the gadget — `options.userAutoCreateTemplate` is read but never set, and is `eval`'d
as a template literal in `passport.js` on failed login, with `require` in scope; (4) exfil via
the already-served static dir (`writeFileSync` → `GET`), char-safe for any flag.
Operational note from ATTEMPTS.md: a tool-output buffering glitch twice fabricated fake
"success"/flag output during the live attempts — both were retracted; the real flag was only
obtained once the operator supplied the running live URL.
