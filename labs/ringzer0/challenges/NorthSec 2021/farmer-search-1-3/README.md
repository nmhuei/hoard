# Farmer Search (1/3)  ·  3 points  ·  NorthSec 2021

## Challenge
RingZer0 practice challenge — **NorthSec 2021**, worth **3** points · author **NSEC 2021 (mbergeron)**. [Challenge page](https://ringzer0ctf.com/challenges/356) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10356/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved this as a search-column oracle. The app accepts arbitrary `table##column` POST keys; valid hidden `user` columns include `login` and `password`.
- The search backend applies SQL `LIKE` semantics, so row `id=3` leaked credentials by substring probing: login `EROTLUND`, password letters `ATS2HM`; the login endpoint then disclosed that only password case was wrong.
- Bounded case-variant testing found the exact credentials `EROTLUND` / `AtS2hm`, and authenticated access revealed `FLAG-900a89583377b83d2cf1d48f57dbbae4`.
- Reproduction lives in `solve/attempt-codex-01/solve.py`; nonce-gated verification lives in `solve/attempt-codex-01/run_verify.py`.

## Dead ends
- `?id=` coerces to an integer; boolean and UNION-style payloads did not affect the rendered detail page.
- Direct SQLi and wildcard login attempts failed; the useful primitive was the search oracle plus the login endpoint's wrong-case hint.
