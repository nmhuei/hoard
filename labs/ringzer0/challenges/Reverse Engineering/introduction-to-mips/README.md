# Introduction to MIPS  ·  3 points  ·  Reverse Engineering

## Challenge
RingZer0 practice challenge — **Reverse Engineering**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/53) (login required).

> Download the file MD5 sum: dbbaf2eedcd6b27bbc205fb3a2b97ecf

## Handout
```
handout/
└── dbbaf2eedcd6b27bbc205fb3a2b97ecf.zip
```

## Analysis
- `attempt-codex-01` unpacked a single 32-bit little-endian MIPS ELF, not stripped.
- `main` reads a password string, computes `1337 + 0x2c1de0 = 2892569`, compares that to `atoi(input)`, and prints `FLAG-ak3j3ka%s` with the original input on success.
- Repro script: `solve/attempt-codex-01/solve.py`; nonce-gated sandbox reproduction emitted `FLAG-ak3j3ka2892569`.

## Dead ends
- None. The straight MIPS disassembly path recovered the candidate.
