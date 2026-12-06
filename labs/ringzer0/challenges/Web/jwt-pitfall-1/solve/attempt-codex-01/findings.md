---
model: gpt-5.5
approach: JWT cookie inspection and algorithm/claim tampering
outcome: flag
phase: done
confidence: high
---

## Notes

Session launched against `attempt-codex-01`.

- 2026-07-03: First lane is the challenge-native web/JWT path: fetch the live service, inspect response/cookies, decode any JWT, then try low-risk token mutations against the challenge service.
- 2026-07-03: Baseline service redirects once and sets `auth=<JWT>`, then `/index.php` with the issued cookie returns `You are not admin`. Decoded issued JWT header is `{"typ":"JWT","alg":"HS256"}` and payload includes `{"username":"guest","chal":"1","exp":...}`.
- 2026-07-03: `alg:none` auth-cookie variants produced HTTP 500, so the accepted pitfall was not unsigned tokens. Weak HS256 secret probe found `secret='ringzer0'`; changing only `username` from `guest` to `admin` while preserving `chal` and `exp` returned `Welcome back admin: FLAG-0d319fe35c22a41c6706b9a789d4d11e`.
- 2026-07-03: Final reproducer is `solve.py`. `verify_flag` reran it from a fresh service-issued JWT and saw both the candidate and nonce `VERIFY-JWT-PITFALL-1-20260703-003` in one output. Tool caveat: its format heuristic expected `SEKAI{...}`, but RingZer0 README states this comp uses `FLAG-...`.
- 2026-07-03: Candidate recorded in `meta.yml`; submission is human-only for RingZer0.
