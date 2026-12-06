# Hash me reloaded  ·  3 points  ·  Coding Challenges

## Challenge
RingZer0 practice challenge — **Coding Challenges**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/14) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10014/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved the remote coding service by decoding the binary message into bytes, computing SHA-512, and submitting the digest within the 2-second window. Two fresh nonce-bearing runs of `solve/attempt-codex-01/solve_hash_me_reloaded.py` reproduced `FLAG-jz145p93ei75buh1kpx9bul9xl`.

## Dead ends
- None for attempt 01; the service statement directly matched the working SHA-512 lane.
