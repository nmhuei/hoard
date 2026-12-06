# Knight Portal (2/3)  ·  2 points  ·  NorthSec 2021

## Challenge
RingZer0 practice challenge — **NorthSec 2021**, worth **2** points · author **NSEC 2021 (mbergeron)**. [Challenge page](https://ringzer0ctf.com/challenges/351) (login required).

> Part 1 is required for this challenge. Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10351/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- 2026-07-03 / Codex attempt 01: Route handling includes `<path>.php`; `php://filter/convert.base64-encode/resource=config` leaks `config.php`, including the RS256 private key. `home.php` prints `flag2` when session id is `1`.
- Repro path: leak `config.php`, sign an RS256 JWT with `userId: 1`, send it as `Authorization: Bearer ...` to `/login`, then fetch `/home`.
- Candidate flag self-reproduced with nonce: `FLAG-fcda9180bc68abcfbdfeb8324a1337af`.

## Dead ends
- `alg:none` JWTs are rejected by `firebase/php-jwt` as unsupported.
- Login SQL injection was not viable because `/login` uses prepared SQLite statements.
