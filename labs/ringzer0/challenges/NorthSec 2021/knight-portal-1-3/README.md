# Knight Portal (1/3)  ·  2 points  ·  NorthSec 2021

## Challenge
RingZer0 practice challenge — **NorthSec 2021**, worth **2** points · author **NSEC 2021 (mbergeron)**. [Challenge page](https://ringzer0ctf.com/challenges/350) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10350/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 found the router includes `<route>.php`; arbitrary route names leak PHP include warnings, and `/home` is a real protected page.
- The route include accepts PHP stream wrappers. Requesting `php://filter/convert.base64-encode/resource=index` is included as `index.php` and discloses the source, which contains `#FLAG-1f9e2efa74bee2010b18d4ef01c908eb (1/3)`.
- Reproducer: `solve/attempt-codex-01/solve.py` fetches the filtered `index.php` source and extracts the `FLAG-...` token. Nonce-gate reproduction passed in attempt 01.

## Dead ends
- Direct login guesses and JWT tampering were not needed: `alg:none`, small `userId` changes, admin-ish claims, and simple HS256 guesses did not unlock authenticated content.
