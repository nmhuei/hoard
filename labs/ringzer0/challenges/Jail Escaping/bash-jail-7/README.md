# Bash Jail 7  ·  12 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **12** points · author **Garigouster**. [Challenge page](https://ringzer0ctf.com/challenges/260) (login required).

> User: level7 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10260

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10260

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- attempt-codex-01 could not authenticate to level7 because the required password is the Bash Jail 6 flag, and the local Bash Jail 6 candidate is still missing.
- While trying to recover the prerequisite, level6 was reconfirmed as a stdout/stderr-suppressed bash jail with a restrictive live filter; SFTP is unavailable (`Garbage packet received`), and `uniq flag-pattern|wall`, editor/interpreter tty lanes, and HTTP-server-style expansion lanes did not yield a flag.

## Dead ends
- Do not retry level7 SSH with Bash Jail 5's flag; it is only the level6 password.
- Do not assume the older Bash Jail 5 public brace-expansion HTTP-server trick applies unchanged to level6; this live filter blocks the required syntax and command letters.
