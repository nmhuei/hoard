# I forgot my password  ·  3 points  ·  Exotic Data Storage

## Challenge
RingZer0 practice challenge — **Exotic Data Storage**, worth **3** points · author **mbergeron**. [Challenge page](https://ringzer0ctf.com/challenges/309) (login required).

> http://challenges.ringzer0ctf.com:10309/

Connect / go to:
- http://challenges.ringzer0ctf.com:10309/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved via Mongo-style PHP bracket operator injection. `username=admin&password[$ne]=x` authenticates but only returns `Welcome. Keep looking, the flag is not here.`
- The forgotten admin password is recoverable with the `password[$regex]` boolean oracle. Exact live-oracle recovery gives `FLAG-fa37ff8c565fb91f056d29eebf40e137`.
- Sandbox nonce verification passed with `solve/attempt-codex-01/solve.py`; candidate is queued for human RingZer0 submission because comp mode is human-only.

## Dead ends
- Scalar SQL/LDAP/common-credential probes returned the same login form and no diagnostics.
- Path/source/config probes found no useful exposed route beyond `/` and `/index.php`.
