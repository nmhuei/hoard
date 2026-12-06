# Just another login form  ·  2 points  ·  Exotic Data Storage

## Challenge
RingZer0 practice challenge — **Exotic Data Storage**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/124) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10124/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: the form posts `username` and `password` to `/`; normal bad credentials return `Wrong username or password`.
- LDAP wildcard login works: `username=admin&password=*` returns `Welcome to the LDAP World!` and candidate flag `FLAG-38i65201RR4B5g1oAm05fHO0QP`.
- Reproduced twice with `solve/attempt-codex-01/solve.py --nonce ...`; platform submission is still human-only.

## Dead ends
- SQL-style `' OR '1'='1` payloads, PHP array/NoSQL-style `[$ne]`/`[$regex]` parameters, and malformed LDAP filter syntax did not bypass the login.
