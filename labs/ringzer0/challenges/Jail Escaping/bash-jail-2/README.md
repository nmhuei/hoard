# Bash Jail 2  ·  2 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/219) (login required).

> User: level2 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10219

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10219

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- 2026-07-02 codex attempt 01: Level 2 filters `b`, `d`, `k`, `s`, semicolon, ampersand, and space, then runs `eval` on `echo Your command is: $input`. Payload `x$(</home/level2/flag.txt)` avoids the filter and uses Bash's `$(<file)` shortcut to expand the flag through the evaluated echo.

## Dead ends
- Direct commands such as `id`, `pwd`, `ls`, `bash`, `sh`, `/bin/sh`, and direct `cat /home/level2/flag.txt` are rejected by the filtered-character check.
