# Level2 Pwnage Linux x86_64  ·  4 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **4** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/166) (login required).

> User: x64_user Password: rztpwnx64 ssh challenges.ringzer0ctf.com port 10166

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10166

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 confirmed `/Challenges/level2` is SUID `chal2`; `/Challenges/Flags/level2.flag` is only readable by `chal2`. The binary is non-PIE, executable stack, and vulnerable through `printf(argv[1] copy)` rather than a direct overflow.
- Format-string map: copied buffer starts at positional arg 8; `%145$p` leaks a stable argv stack pointer in one shell; likely saved RIP slot is `argv - 0x1a0`.

## Dead ends
- Straight `%hn/%hn` stack return overwrite is blocked by argv NUL constraints: one 6-byte stack pointer can be end-padded to a canonical 8-byte pointer, but multiple address slots corrupt each other’s high bytes.
- `.fini_array` single-address overwrite is possible in principle at `0x600868`, but the tested `%n` write-to-main path requires about 4 MB of output and deadlocked the current runner before proving a useful re-entry.
