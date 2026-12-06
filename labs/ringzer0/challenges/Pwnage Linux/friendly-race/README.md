# Friendly race  ·  5 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **5** points · author **Garigouster**. [Challenge page](https://ringzer0ctf.com/challenges/180) (login required).

> It will be friendly as this ! User: pwnage_x86_64 Password: m86e99Q230W701L ssh pwnage_x86_64@challenges.ringzer0ctf.com port 10180

Connect / go to:
- https://ringzer0ctf.com/ssh://pwnage_x86_64@challenges.ringzer0ctf.com:10180
- https://www.youtube.com/watch?v=wSQs1o5ixeg

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `racedata` is SUID/SGID `pwn_racedata` and can read `flag/racedata.flag` (`400 pwn_racedata:pwn_racedata`). Reversing shows it copies the flag into `/home/pwnage_x86_64/tmp/.XXXXXX`, prints that temp path, then closes and unlinks it; intended solve is a temp-file race.

## Dead ends
- 2026-07-02 Codex attempt 01: current remote `tmp/` contains an unlistable subdirectory (`tmp` is `1773`, link count 3). `racedata` aborts during its purge with `Couldn't delete temporary file: Is a directory`, before it creates/prints the temp flag file. Shell/C watcher and exact-path open/hardlink races are implemented in `solve/attempt-codex-01/`, but need a clean `tmp/` or the unknown subdirectory removed.
