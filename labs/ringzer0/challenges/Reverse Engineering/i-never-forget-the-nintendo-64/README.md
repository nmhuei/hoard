# I never forget the Nintendo 64  ·  3 points  ·  Reverse Engineering

## Challenge
RingZer0 practice challenge — **Reverse Engineering**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/36) (login required).

> Download the file MD5 sum: 1c51a4cd0d5ac45b8b228e93cef1dd03

## Handout
```
handout/
└── 1c51a4cd0d5ac45b8b228e93cef1dd03.zip
```

## Analysis
- Codex attempt 01: ZIP contains an unstripped x86-64 ELF. `main` checks `atoi(input) == 0x2398abf2 + 0x4bdbedfa`, so the password is `1869912556`. The success `printf("Good job FLAG-%x%i", sum + 0x539, sum)` emits `FLAG-6f749f251869912556`; reproduced by `solve/attempt-codex-01/solve.py` with nonce-gated verification.
