# Area 51  ·  1 point  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/48) (login required).

> Access to this area is restricted using some secure .htaccess

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 identified the intended `.htaccess` bypass: use HTTP `PUT` on `https://ringzer0ctf.com/challenges/48`. Public writeups and local unauthenticated probing agree that `GET` is login/protected while the bypass is method-based; `solve/attempt-codex-01/solve.py` implements the final authenticated `PUT` extractor.
- Codex attempt 01 later extracted the public-corroborated candidate `FLAG-w4KRr557y626izv567758O52` from a writeup and nonce-gated it locally with low confidence. This should be submitted through the logged-in RingZer0 browser to confirm account/platform correctness.

## Dead ends
- Unauthenticated `PUT` does not reveal the account flag: it redirects/lands on the generic challenges shell. Chrome extension control was unavailable in this session, and no sanctioned RingZer0 session handoff file was present, so the per-account `FLAG-*` was not captured or reported.
