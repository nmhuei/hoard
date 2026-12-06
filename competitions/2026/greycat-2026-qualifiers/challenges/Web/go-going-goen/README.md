# Go Going Goen  ·  Web

## Challenge

> "LinkedOut" — a LinkedIn-games parody. 3 sequential stages; clear stage1 (pinpoint/Wordle) → stage2 (queens) → stage3 (tango), then buy the flag at the end.

Remote: `http://challs.nusgreyhats.org:34167?token=tt_w2oRAO3oyKe2d5Xg3CRTF-pSe56KQhlIw6xFRZabLQQ` (team token in query string; may rotate per redeploy — refresh from current challenge URL if you get 401s)

## Handout

```
handout/
├── constants.py
├── frontend-index.js
├── models.py
├── router.py
├── service.py
├── stage1/
│   ├── constants.py
│   ├── models.py
│   ├── router.py
│   ├── service.py
│   ├── wordbank.py
│   └── wordlist.txt
├── wordbank.py
└── wordlist.txt
```

## Analysis

- Backend is uvicorn Python/FastAPI (NOT Go despite the title; "Go Going Goen" is theme wordplay), frontend React/Vite SPA.
- Stage gating enforced server-side (403 `stage_locked`, can't skip; stageN source download also gated).
- Auth: `POST /api/auth/session?token=<TOKEN>` → `ggg_session` cookie (itsdangerous-style signed). Fresh 2026-05-30 23:18 +08 auth maps to user_id 10, "team".
- Endpoints: `/api/me` `/api/progress` `/api/reset` `/api/downloads/{stageN}` (gated); v1 pinpoint `/status /guess /diagnostics /reset`; v2 queens `/board /add /remove /submit`; v3 tango `/status /ledger /ledger/refresh /submit /buy-flag` (402 on insufficient funds → economy exploit).

**Stage 1 (pinpoint) — the blocker.** Blind 5-letter Wordle: result is only "correct"/"wrong", no letter feedback → must KNOW the answer.
- Answer is GLOBAL (`answer_for` ignores user_id/instance_seed — same for every team): `answer = sorted(subset)[int(sha256(secret+b":answer")[:8]) % K]`, `subset = sorted(Random(int(sha256(secret)[:8])).sample(words, K))`, K = `subset_size` (~2200, sampled 74/500 valid observed).
- Only secret leak = `GET /api/v1/pinpoint/diagnostics?token=` TIMING ORACLE (`router.py::_attest_diagnostics_token`): compares `token` vs `settings.pinpoint_token` char-by-char, early `break` on mismatch, runs `DIAGNOSTICS_ATTEST_ROUNDS` SHA-256 (~`target_ms`) per matched leading char. Latency model `base + matched*target_ms + noise`. Recover `pinpoint_token`, assume == WordBank `secret` (must be, else unsolvable), compute answer offline. 401 unless `token` length AND all chars match.
- Free membership oracle: invalid-wordlist guesses raise `InvalidGuess` BEFORE consuming a guess → probe subset membership for free (members cost a guess). Used to pin K against a 500-word labelled probe.
- Constants: GUESS_LIMIT=5, gate capacity 3, reset cooldown 30s. `reset` rotates via deterministic `rotated_answer` (NOT `answer_for`) — so a fresh/never-reset user's `puzzle_answer == answer_for()`. Each valid `submit_guess` runs `WordBank.contains()` = O(K²) ≈ 4.8M HMAC ≈ 5–10s CPU (anti-bruteforce + server-wide latency source).

**Reusable scaffolding.**
- Session bootstrap: `s = requests.Session(); s.post(f"{BASE}/api/auth/session?token={TOKEN}")` → `ggg_session` cookie. BASE = `http://challs.nusgreyhats.org:34167`.
- Local answer derivation verified against handout `wordbank.py`: `answer_for(words, secret, K)` = `words_for_instance(words,secret,K)[int(sha256(secret+b":answer")[:8]) % len(subset)]`; `words_for_instance` = `sorted(Random(int(sha256(secret)[:8])).sample(unique_sorted_5letter_words, K))`. Universe = sorted-unique 5-letter words from `handout/wordlist.txt`. K pinned by brute-forcing K vs the 500-label membership probe.
- Diagnostics timing oracle is in `router.py`; WordBank derivation/`answer_for`/`contains` in `wordbank.py`.

## Dead ends
- Concurrent/parallel timing probes — shared FastAPI threadpool masks the correct char's heavy SHA-256 compute.
- Serial timing recovery under PEAK load — per-char `target_ms` swamped by ±1.5–2.5s threadpool/queue jitter. 8-sample round-robin: even guaranteed-matched-0 anchors spread ~600ms; min-of-8 doesn't converge. Naive 64-char × N-sample × L-position sweep is infeasible/DOS-ish under load.
- TIMING PATH DEFINITIVELY CLOSED (2026-05-31 09:26 +08, low-load test): matched=0 diagnostics floor collapsed to ~0.5s (earlier 3.7–6.7s was pure threadpool load, since matched=0 runs zero hash rounds). Decisive n=20 head-to-head (J/j/G/c vs baselines) shows ZERO separation; per-char target_ms is below network jitter (~±0.15s) from our vantage. Char-by-char secret recovery is impossible remotely even at low load. Likely intended to be solved from a low-RTT vantage near the server, or via a non-timing signpost in the challenge description.
- `crane` is frontend fallback-only, operator confirmed not the answer.
- Cross-user/shared-DB reads banned by rules.
- Non-timing safe probes at 2026-05-30 23:18 +08 were dry: `/openapi.json`/`/docs`/`/redoc` fall through to SPA; `/api/openapi.json` and source maps are 404; live JS hash matches `handout/frontend-index.js`; stage2/3 download canonicalization/HEAD/Range variants stay 403/404/405; tampered own cookie becomes anonymous; locked stage APIs stay 403.
- 45+ low-entropy diagnostics operator-token candidates all 401.
- Public search (CTFtime, Grey Cat site repo, GitHub code/commit/gist) dry for challenge-specific strings.
- `/metrics` → 401 WWW-Authenticate: Bearer; `/healthz` leaks only internal DB endpoint — both rabbit holes.
