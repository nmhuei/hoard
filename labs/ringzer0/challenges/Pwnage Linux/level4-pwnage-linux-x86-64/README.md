# Level4 Pwnage Linux x86_64  ·  7 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **7** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/168) (login required).

> User: x64_user Password: rztpwnx64 ssh challenges.ringzer0ctf.com port 10168

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10168

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: `/Challenges/level4` is SUID `chal4`; flag file is `/Challenges/Flags/level4.flag` (`0400 chal4:root`). The binary is a tiny x86_64 format-string target: zeroed 0x400 stack buffer, `strncpy(argv[1], 0x3ff)`, vulnerable `printf(buffer)`, then only `putchar('\n')`.
- Codex attempt 01: libc from target downloaded; useful offsets: `__libc_start_main=0x23f90`, `system=0x52290`, `/bin/sh=0x1b45bd`, libc `pop rdi; ret=0x23b6a`. User buffer appears at printf positional arg 8; saved `__libc_start_main+243` leak appears at arg 143 in short probes.

## Dead ends
- Codex attempt 01: simple `%s` stack probes did not expose flag contents; existing stack pointer `%hhn` probes around args 145/151/160/170 did not redirect control flow.
- Codex attempt 01: argv NUL semantics block straightforward GOT/ROP pointer embedding. Extra ignored argv strings are visible as later raw stack words, but NUL separators aligned in the wrong bytes for canonical stack/libc pointers during this attempt.
