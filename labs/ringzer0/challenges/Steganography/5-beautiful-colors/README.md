# 5 beautiful colors  ·  3 points  ·  Steganography

## Challenge
RingZer0 practice challenge — **Steganography**, worth **3** points · author **PublicName**. [Challenge page](https://ringzer0ctf.com/challenges/208) (login required).

> Download the file MD5 sum: bf581c561411f3e3aeeb45e93a3880e9

## Handout
```
handout/
└── bf581c561411f3e3aeeb45e93a3880e9.zip
```

## Analysis
- Codex attempt 01 unpacked the zip to a single 526x448 RGB PNG. Raw RGB LSB streams were constant/no-text; the visible image text reads `POLYHACK`, yielding candidate `FLAG-POLYHACK`.
- Candidate `FLAG-POLYHACK` was nonce-reproduced by `solve/attempt-codex-01/run_verify.py` with nonce `beautiful-colors-codex01-1783016577`. Status remains `solving` until RingZer0 manual browser submission confirms it.
