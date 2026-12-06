# Cracking the Vault — web — 100 pts

> **Submission Writeup** — organiser hand-in ticket (short).

**Flag:** `boroCTF{th3_p@th_l3ss_tr@vers3d}`

## 1. Solve script

`solve/solve.py` — fetches the landing page and regexes the flag from the raw HTML source.

Equivalent one-liner: `curl -s https://qphi2o7slkwc.boroctf.com/ | grep -oE 'boroCTF\{[^}]*\}'`

## 2. TL;DR — vuln + how to solve (≤100 words)

The "banking system" performs all authentication in client-side JavaScript. The inline `<script>` hardcodes `const correctPassword = "passworduwu"` and embeds the flag string directly in the page HTML. No server-side check exists. Reading the raw page source with `curl` (or browser DevTools) reveals the flag without any login attempt. Classic client-side secret exposure: secrets shipped to the browser are readable by anyone who views source.

## 3. Model used + how long it took

Model: Claude Opus 4.8. Time: ~2 min (single attempt).

## 4. Steering / particular prompts (chain of thought)

Challenge description irony ("would never store the password somewhere in plain sight") pointed directly at client-side source inspection. First action: `curl -s <url> | grep boroCTF` — flag present in raw HTML on first fetch, no further steps needed.
