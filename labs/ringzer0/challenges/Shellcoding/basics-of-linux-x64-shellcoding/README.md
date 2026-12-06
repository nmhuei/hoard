# Basics of Linux x64 shellcoding  ·  2 points  ·  Shellcoding

## Challenge
RingZer0 practice challenge — **Shellcoding**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/127) (login required).

> Execute your shellcode User: level1 Password: 50g8O1R0C42nP7N ssh challenges.ringzer0ctf.com port 10127

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10127

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved with null-free Linux x64 shellcode. The service accepts textual `\x..` bytes, but payloads containing embedded NUL bytes crashed/truncated; the working payload avoids `00` encodings, opens `/home/level1/level1.flag`, reads to the stack, and writes stdout.
