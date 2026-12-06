# JWT pitfall 1  ·  3 points  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/307) (login required).

> Go to Challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10307/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: service sets an `auth` JWT for `{"username":"guest","chal":"1","exp":...}` signed with HS256. The weak signing secret is `ringzer0`; re-signing the same claims with `username` changed to `admin` returns the flag.
- Reproducer: `solve/attempt-codex-01/solve.py` fetches a fresh guest token, preserves `chal`/`exp`, signs admin with secret `ringzer0`, and extracts `FLAG-0d319fe35c22a41c6706b9a789d4d11e`.

## Dead ends
- `alg:none` in the real `auth` cookie produced HTTP 500 rather than admin access; the working pitfall is weak HS256 secret, not unsigned-token acceptance.
