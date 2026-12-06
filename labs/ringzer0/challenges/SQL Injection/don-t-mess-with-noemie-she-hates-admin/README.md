# Don't mess with Noemie; she hates admin!  ·  3 points  ·  SQL Injection

## Challenge
RingZer0 practice challenge — **SQL Injection**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/52) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10052/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 mapped the login form at `http://challenges.ringzer0ctf.com:10052/`: POST fields are `username` and `password`; page hint says "Username is not admin this time".
- The input filter blocks `;`, `#`, `=`, and `--`, but single quotes and comparison operators are accepted. A no-comment username payload balanced by the server's trailing quote works: username `' OR 2>1 OR 'x' LIKE '` with password `x`.
- Repro script: `solve/attempt-codex-01/solve.py`; nonce-gated reproduction yielded `FLAG-Yk3Hfovvb5kALU9hI2545MaY`.

## Dead ends
- Direct `admin` login, quote-plus-comment payloads, and equals-based `OR 1=1`/`UNION` tests were blocked or returned the normal wrong-login response.
