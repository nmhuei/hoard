# boroGPT — web — 200 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{pub1ic_k3y_g0es_both_ways}`

## 1. Solve script

`solve/solve.sh` — three-step bash script: fetches the webpack sourcemap to discover hidden v0 routes, leaks the admin JWT from the dev users endpoint, then fires a Jinja2 SSTI payload to read `/flag.txt`.

## 2. TL;DR — vuln + how to solve (≤100 words)

`/static/main.js.map` (shipped to prod) exposes a "Legacy dev client - DO NOT SHIP" file revealing three hidden routes gated by `X-Dev-Mode: true`. `GET /api/v0/users` with that header leaks an admin RS256 JWT (the intended path was public-key-as-HMAC JWT confusion using `/api/v0/jwks`, hence the flag). With the admin token, `POST /api/v0/render` runs user templates through Jinja2 — SSTI via `cycler.__init__.__globals__.os.popen("cat /flag.txt").read()` yields the flag.

## 3. Model used + how long it took

Model: Claude Opus 4.8 (1M context). Time: ~2 attempts; attempt-01 missed the sourcemap and stalled on v1 chat only; attempt-02 found the sourcemap lead and solved end-to-end in one session (~20 min total).

## 4. Steering / particular prompts (chain of thought)

After attempt-01 found only a canned chatbot stub, the second attempt was steered to "check for JS sourcemaps before anything else on a webpack app." From there the chain was: sourcemap -> hidden routes -> `X-Dev-Mode` header -> users endpoint -> leaked JWT -> render endpoint -> SSTI gadget. No special prompts beyond "escalate to SSTI once you have an authenticated template renderer."
