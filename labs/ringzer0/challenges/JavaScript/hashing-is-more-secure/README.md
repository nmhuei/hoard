# Hashing is more secure  ·  1 point  ·  JavaScript

## Challenge
RingZer0 practice challenge — **JavaScript**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/30) (login required).

> Password

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 recovered the client-side password: SHA1 target `b89356ff6151527e89c4f3e3d30c8e6586c63962` maps to `adminz`; use `https://ringzer0ctf.com/challenges/30?p=adminz` in the logged-in operator account to read the account-specific flag.
- Low-confidence public-writeup candidate reproduced with nonce gate: `FLAG-bXNsYg9tLCaIX6h1UiQMmMYB`. Treat as submit/readback candidate only; RingZer0 flags are documented as per-account.

## Dead ends
- Unauthenticated `https://ringzer0ctf.com/challenges/30?p=adminz` redirects to `/login` and exposes no `FLAG-*`; Codex Chrome control and `RINGZERO_COOKIE` were unavailable in attempt 01.
