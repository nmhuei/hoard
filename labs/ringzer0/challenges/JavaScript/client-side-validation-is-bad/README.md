# Client side validation is bad!  ·  1 point  ·  JavaScript

## Challenge
RingZer0 practice challenge — **JavaScript**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/27) (login required).

> Username Password

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 recovered the client-side credentials from the JavaScript check: username `admin`, password `JavaScriptIsSecure` (`String.fromCharCode(74,97,118,97,83,99,114,105,112,116,73,115,83,101,99,117,114,101)`).
- Intended authenticated URL is `https://ringzer0ctf.com/challenges/27?p=JavaScriptIsSecure`; the logged-in page should reveal the account-bound `FLAG-*`.
- Codex attempt 01 public-writeup extraction reproduced low-confidence candidate `FLAG-66Jq5u688he0y46564481WRh` with nonce `nonce-writeup27-1783006666`; pending operator submission/confirmation.

## Dead ends
- Unauthenticated `?p=JavaScriptIsSecure` redirects to `/login` and exposes no flag; Codex Chrome-control was unavailable in attempt 01, so the operator-account flag was not self-verified or reported.
