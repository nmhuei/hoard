# Linux x64 shellcoding level 3  ·  6 points  ·  Shellcoding

## Challenge
RingZer0 practice challenge — **Shellcoding**, worth **6** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/131) (login required).

> Execute your shellcode User: level3 Password: level2 flag ssh challenges.ringzer0ctf.com port 10127

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10127

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved via SSH shellcoding. Level3 requires the level2 flag as password; attempt first recovered `FLAG-351p97Rd81169t7d4904K6031S` from level2 using a 48-byte inline-path payload.
- Working level3 payload is 48 bytes and avoids bad chars `0a 0d 2f 2e 62 48 98 99 30 31`: inline `level3,flag`, patch comma to dot at runtime, `open`, `read`, `write`, and use `sub reg,reg` instead of `xor` to avoid byte `31`.
- Candidate `FLAG-GSqrWoJEFRCbfNKUMNiTs3sYiM` reproduced with `verify_flag` nonce `VERIFY-lx64lvl3-20260703-001`; queued for human submission.
