# Intro To Sparc  ·  3 points  ·  Reverse Engineering

## Challenge
RingZer0 practice challenge — **Reverse Engineering**, worth **3** points · author **Ian-Kyle Wagner **. [Challenge page](https://ringzer0ctf.com/challenges/270) (login required).

> Download the file MD5 sum: 966b688defd2819d8354f08b821dc349

## Handout
```
handout/
└── 966b688defd2819d8354f08b821dc349.zip
```

## Analysis
- Codex attempt 01: the zip contains an unstripped 32-bit big-endian SPARC ELF. `main` prompts for a hex key and compares it against `0x464c4147` (`FLAG`).
- `show_flag` writes four immediate words to a stack buffer: `SPAR`, `C1S3`, `XC3L`, `L3NT`; with format `FLAG-%s`, the candidate is `FLAG-SPARC1S3XC3LL3NT`.
- Reproducer: `solve/attempt-codex-01/solve.py`.
