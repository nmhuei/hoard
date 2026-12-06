# Login_page — LemonTea

**Flag:** `NHNC{I_F0und_th1s_r3dir3ct_1ssu3_by_r3ading_th3_s0rc3_1n_d0t_N3T_e76fe46b95d64c13b8fe1d735358968d}`

## 1. Solve script
`writeup/submission/solve/solve_webhook.py` — set `CHAL_BASE=http://<instance-id>.chal2.teagod.tech:8002`
and run; needs outbound internet to `webhook.site` (public catch-all callback receiver).

## 2. TL;DR (≤100 words)
Decompiled the ASP.NET handout: an admin bot fetches an attacker-queued path with a one-shot HMAC
capability token appended, then follows redirects itself, stripping `%09`/tab/CR/LF from `Location`
*before* deciding if a hop is cross-origin. `/submit` only blocks a literal `//` prefix, so
`/login?ReturnUrl=/%09/<host>/nonce` slips past both checks: the bot treats the hop as cross-origin,
requests the attacker's host, and forwards `Referer` containing its own `?cap=...` URL — leaking the
capability. Redeem it against the internal SSRF proxy to reach `127.0.0.1:9000/flag`.

## 3. Model + time
Codex (`gpt-5.5`), single attempt (`solve/attempt-codex-01`), ~25 minutes wall-clock (instance creation +
decompile + source review + probing + exploit + fresh-nonce reproduction).

## 4. Steering / prompts
None beyond the standard solve-loop prompt — autonomous decompile-and-source-read approach, self-verified
by re-running the exploit end-to-end with a fresh webhook token/nonce/capability before handing off the
flag.
