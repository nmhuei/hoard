# I love cat  ·  2 points  ·  Forensics

## Challenge
RingZer0 practice challenge — **Forensics**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/252) (login required).

> I love cat! Do you? User: cat Password: cat ssh challenges.ringzer0ctf.com port 10252

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10252

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 connected to the provided SSH service as `cat:cat` from the sandbox. The account is restricted with `rbash`, but `/home/cat/flag.txt` is readable with `cat`, yielding the high-confidence candidate in `meta.yml`.
