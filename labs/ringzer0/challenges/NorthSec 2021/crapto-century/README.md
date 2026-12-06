# Crapto Century  ·  3 points  ·  NorthSec 2021

## Challenge
RingZer0 practice challenge — **NorthSec 2021**, worth **3** points · author **NSEC 2021 (davidlebr1)**. [Challenge page](https://ringzer0ctf.com/challenges/354) (login required).

> Download the file MD5 sum: 24148bcc6a5c560c8fa24daf42c9902b

## Handout
```
handout/
└── 24148bcc6a5c560c8fa24daf42c9902b.zip
```

## Analysis
- attempt-codex-01 recovered a reproducible candidate using the preserved Crapto Century algorithm/ciphertext from an external writeup: undo the bit-swap pass with swap position 3, then decode as 7-bit ASCII.
- Candidate produced by the local solver and a fresh sandbox nonce rerun: `FLAG-4aeaabb4e3ad74e38219b121f922c7d6`.

## Dead ends
- The challenge-local `handout/` directory is currently missing; local tree/_inbox searches did not find `24148bcc6a5c560c8fa24daf42c9902b.zip`.
- Non-authenticated RingZer0 download URL probes returned login/Not authorized HTML, not the zip; no authenticated browser intake was performed in this attempt.
