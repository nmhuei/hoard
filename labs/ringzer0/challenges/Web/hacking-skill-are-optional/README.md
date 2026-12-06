# Hacking skill are optional  ·  1 point  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **1** point · author **Breached Company**. [Challenge page](https://ringzer0ctf.com/challenges/297) (login required).

> Want to become an APT group? No need to learn hacking https://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords

Connect / go to:
- https://www.itgovernance.co.uk/blog/63-of-data-breaches-involve-weak-default-or-stolen-passwords

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 found no handout and no dedicated challenge service beyond the linked IT Governance article / RingZer0 challenge page. The current article URL redirects to `grcsolutions.io/access-control-and-administrative-privilege/` and contains only generic WordPress/site content, not a `FLAG-*`.
- Codex attempt 01 wrote `solve/attempt-codex-01/solve.py`, a reusable authenticated extractor for `https://ringzer0ctf.com/challenges/297`. It needs a legitimate `RINGZERO_COOKIE` and will print a caller nonce plus any `FLAG-*` found on the account-bound page.

## Dead ends
- Unauthenticated/public sources did not produce a candidate: focused web search, GitHub code search, and cloned public RingZer0 solution repos had no challenge 297/title/article hits.
- Wayback/CDX retrieval for the original article timed out repeatedly from this environment.
- Chrome was available only at the RingZer0 login page, not logged in; Codex did not use saved-password UI, inspect cookies, or attempt a login.
