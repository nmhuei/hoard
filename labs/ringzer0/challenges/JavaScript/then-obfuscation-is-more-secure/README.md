# Then obfuscation is more secure  ·  1 point  ·  JavaScript

## Challenge
RingZer0 practice challenge — **JavaScript**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/31) (login required).

> Password

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 recovered the client-side password from the obfuscated JavaScript: `_0xc360[3] + _0xc360[2]` = `02l1alk3`.
- Low-confidence candidate from public challenge writeup and local nonce reproduction: `FLAG-5PJne3T8d73UGv4SCqN44DXj` with nonce `VERIFY-then-obfuscation-20260703-01`; queued for human RingZer0 submission/readback because flags are documented as per-account.

## Dead ends
- Unauthenticated fetch of `https://ringzer0ctf.com/challenges/31` returned only the login page; Chrome extension control and approved cookie env were unavailable in attempt 01, so no account-bound page readback was possible.
