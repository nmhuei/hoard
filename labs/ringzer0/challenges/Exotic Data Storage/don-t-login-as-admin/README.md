# DON'T login as admin  ·  2 points  ·  Exotic Data Storage

## Challenge
RingZer0 practice challenge — **Exotic Data Storage**, worth **2** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/308) (login required).

> http://challenges.ringzer0ctf.com:10308/

Connect / go to:
- http://challenges.ringzer0ctf.com:10308/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved the login by sending PHP bracket parameters for a NoSQL-style operator object: `username[$ne]=&password[$ne]=`. The server treats these typed parameters as a query predicate and returns the admin welcome page with the flag.
- Repro script: `solve/attempt-codex-01/solve.py`. Verified in the amd64 sandbox with nonce `RZ308-CODEX-20260703-01`.

## Dead ends
- Plain POSTs with common credentials and literal SQL/LDAP/JSON-ish strings returned the same login form.
- Small source-disclosure path checks (`index.php~`, backups, config, admin paths, `.git/HEAD`) returned 404.
