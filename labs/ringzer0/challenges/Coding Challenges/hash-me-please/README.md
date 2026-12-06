# Hash me please  ·  2 points  ·  Coding Challenges

## Challenge
RingZer0 practice challenge — **Coding Challenges**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/13) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10013/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- The service gives a fresh 1024-byte message and asks for its SHA-512 digest within 2 seconds at `?r=<digest>`. `solve/attempt-codex-01/solve_hash.py` fetches the prompt, extracts the message between markers, hashes the stripped text, and submits immediately.
- Candidate flag self-verified by fresh nonce-gated rerun: `FLAG-mukgu5g2w932t2kx1nqnhhlhy4`.
