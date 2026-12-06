# Most basic SQLi pattern.  ·  1 point  ·  SQL Injection

## Challenge
RingZer0 practice challenge — **SQL Injection**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/1) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10001/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: service exposes a single POST login form at `http://challenges.ringzer0ctf.com:10001/` with `username` and `password`. Basic SQLi auth bypass using `username=admin&password=' or '1'='1` returns candidate `FLAG-238974289383274893`.
- Candidate was reproduced by `solve/attempt-codex-01/solve.py` in the sandbox with nonce `VERIFY-MBSQLI-20260703-01`; status remains `solving` until RingZer0 human submission confirms it.
