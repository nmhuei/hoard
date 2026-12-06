# Base64 As A Service Reloaded  ·  9 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **9** points · author **Guilt**. [Challenge page](https://ringzer0ctf.com/challenges/234) (login required).

> nc challenges.ringzer0ctf.com 10234 Download the file MD5 sum: ba2a79a6f0f5c5d4791610ae404a4344

## Handout
```
handout/
└── ba2a79a6f0f5c5d4791610ae404a4344.zip
```

## Analysis
- attempt-codex-01: live service on `challenges.ringzer0ctf.com:10234` is a one-shot base64 decoder with stack overflow. Echo is C-string based; decoded NUL truncates output.
- attempt-codex-01: leaked stable canary `00 ab 31 cc a2 ee 43 db`; layout is `buf[520] | canary | saved_rbp | saved_rip`; original saved RBP `0x7ffff81869b0`, original saved RIP `0x400d44`; preserving canary and returning to `0x400d44` exits normally.

## Dead ends
- attempt-codex-01: local `handout/` is empty and unauthenticated guessed handout URLs only returned login/download-center HTML; Chrome extension access was unavailable in this session, so authenticated handout recovery was blocked.
- attempt-codex-01: stack shellcode over guessed stack range `0x7ffff8186400..0x7ffff8186a00` produced no shell/flag output; likely NX or address miss.
- attempt-codex-01: naive bytewise ret2win/BROP scans were too slow/noisy; next attempt should either recover the binary or implement a tighter BROP leak path.
