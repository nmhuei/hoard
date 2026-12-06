# Linux x64 shellcoding level 2  ·  4 points  ·  Shellcoding

## Challenge
RingZer0 practice challenge — **Shellcoding**, worth **4** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/128) (login required).

> Execute your shellcode User: level2 Password: level1 flag ssh challenges.ringzer0ctf.com port 10127

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10127

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved via SSH shellcoding. Level 2 bans `0a 0d 2f 2e 62 99` and caps shellcode at 50 bytes; the working 48-byte payload uses relative path `level2.flag` from `/home/level2`, with inline `level2,flag` patched to `level2.flag` at runtime, then `open/read/write`.
- Candidate `FLAG-351p97Rd81169t7d4904K6031S` reproduced through the nonce gate with `VERIFY-lx64lvl2-20260703-001`; queued for human submission.
