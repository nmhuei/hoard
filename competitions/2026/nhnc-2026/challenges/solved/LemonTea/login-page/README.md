# Login_page  ·  LemonTea · 500 pts

## Challenge

**Remote:** `http://tpe.chal2.teagod.tech:8002/`

I don't know how to type the description XD 

http://tpe.chal2.teagod.tech:8002/
> Note: This is not the part of the challenge please don't attack it

## Handout

- `chal.zip`

## Analysis

- Codex attempt `solve/attempt-codex-01/solve_webhook.py` decompiled the .NET handout, found the admin-bot capability flow, and exploited the tab-stripping redirect mismatch: `/login?ReturnUrl=/%09/<webhook>/<nonce>` makes the bot leak its one-shot `cap` in `Referer`.
- The leaked capability encodes the random resource path. Redeeming it at `<resource>?target=http://127.0.0.1:9000/flag&cap=<cap>` returns the internal flag.
- Self-reproduced with a fresh webhook token and fresh capability in `solve/attempt-codex-01/solve_webhook_verify.out`; candidate flag is in `meta.yml`.
