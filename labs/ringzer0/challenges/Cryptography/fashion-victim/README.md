# Fashion Victim  ·  2 points  ·  Cryptography

## Challenge
RingZer0 practice challenge — **Cryptography**, worth **2** points · author **GoSec CTF 2014**. [Challenge page](https://ringzer0ctf.com/challenges/156) (login required).

> Old fashion TV full of snow! Start the challenge

Connect / go to:
- https://ringzer0ctf.com/challenges_page/tv_091091d3cfcf927ea012e773b60f9010.html

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: fetched the challenge-owned TV page and assets; `/images/tv.gif` is a 31-frame black/white static GIF. Stacking/counting frame pixels reconstructs a portrait of Steve Jobs. Reproducible solver: `solve/attempt-codex-01/solve.py`; derived low-confidence RingZer0 candidate is `FLAG-SteveJobs` via `solve/attempt-codex-01/derive_candidate_flag.py`.

## Dead ends
- No `FLAG-...` string appears in the public HTML, GIF metadata, unauthenticated `/challenges/156` response, or login-gated public writeup routes. Candidate `FLAG-SteveJobs` is self-reproduced but still needs human platform confirmation.
