# ACL rulezzz the world.  ·  2 points  ·  SQL Injection

## Challenge
RingZer0 practice challenge — **SQL Injection**, worth **2** points · author **Mart**. [Challenge page](https://ringzer0ctf.com/challenges/2) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10002/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Attempt `solve/attempt-codex-01`: the service has a single POST parameter `username`. Injecting `admin' OR 1=1-- -` returns all ACL rows, including the `flags` group description `FLAG-sdfoip340e89rfuj34woit`.
- Candidate flag was nonce-gate reproduced by `solve/attempt-codex-01/solve.py`; status remains `solving` until operator submits/accepts on RingZer0.
