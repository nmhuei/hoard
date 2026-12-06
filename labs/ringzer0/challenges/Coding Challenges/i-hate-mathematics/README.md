# I hate mathematics  ·  3 points  ·  Coding Challenges

## Challenge
RingZer0 practice challenge — **Coding Challenges**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/32) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10032/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: Remote service is an HTTP timed math challenge. The prompt mixes decimal, `0x...` hexadecimal, and bare binary operands; solving a fresh prompt and submitting `/?r=<answer>` within the 2-second window returns the per-account flag.
- Candidate flag self-reproduced by `solve/attempt-codex-01/solve_service.py`: `FLAG-JsxIhjHJekAiVaxJlNe2PAYZ`.
