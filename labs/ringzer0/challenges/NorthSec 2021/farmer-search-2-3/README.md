# Farmer Search (2/3)  ·  2 points  ·  NorthSec 2021

## Challenge
RingZer0 practice challenge — **NorthSec 2021**, worth **2** points · author **NSEC 2021 (mbergeron)**. [Challenge page](https://ringzer0ctf.com/challenges/357) (login required).

> Part 1 is required for this challenge. Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10357/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `?id=1` exposes the hidden Administrator detail row but no flag; the admin image path is `/image/848bedc8841241cf5f6ba94dd97c9e20/` with no filename.
- The search form accepts nested fields like `user##login` and `user##password`; values are matched with SQL `LIKE`, so wildcard/substrings can be used as an oracle over hidden fields.
- Multiple search fields are ORed, not ANDed. To target a row, query one hidden field at a time and check whether the row's organization appears in the returned cards.
- For `The Singing Artichoke` / Bo Chandler, the oracle recovered login `bchandler` and case-insensitive password `FCRC53`. The login form leaks `Hint: Password case is wrong` for incorrect case; exact password `FCrC53` logs in and prints the flag.
- Candidate flag, manually nonce-verified in `solve/attempt-codex-01/solve.py`: `FLAG-900a89583377b83d2cf1d48f57dbbae4`.

## Dead ends
- Obvious SQL login payloads (`' OR '1'='1`, comments), PHP array/operator smuggling, and extra `user##is_admin`/`user##flag` fields did not authenticate.
- `/index.php~`, `/index.php.bak`, `.git`, `robots.txt`, source/debug query toggles, and obvious admin image filenames did not expose source or a flag.
- `/image/.../` directory listing is forbidden; path normalization reaches the app root but did not expose files outside the served tree.
