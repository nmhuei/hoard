# Looking for password file  ·  1 point  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/75) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10075/?page=lorem.php

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01: the `page` parameter is a local file include. Requesting `?page=/etc/passwd` renders passwd contents inside the challenge HTML. The `nobody` GECOS field contains the candidate flag: `FLAG-zH9g1934v774Y7Zx5s16t5ym8Z`.
- Reproduction: `python3 solve/attempt-codex-01/verify_reproduce.py --nonce <nonce>` fetches `/etc/passwd`, extracts the `nobody` line, and prints the flag with the nonce.

## Dead ends
- None for attempt 01; the direct LFI lane landed.
