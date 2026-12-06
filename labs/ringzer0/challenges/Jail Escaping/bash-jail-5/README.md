# Bash Jail 5  ·  6 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **6** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/222) (login required).

> User: level5 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10222

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10222

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- `attempt-codex-01`: Recovered prerequisite level4 flag live by starting `python -m SimpleHTTPServer` in level4 and fetching `/flag.txt` from an escaped level1 shell over `http://127.0.0.1:8000/flag.txt`.
- Level5 bans `b d k s c t r ? * / < > & $` and runs ``output=`$input < /dev/null` &>/dev/null``. The working payload uses brace expansion to synthesize the forbidden letters in `python -m SimpleHTTPServer` without typing them: `eval eval py{o..u}hon\\ -m\\ SimpleHTTPSe{q..v}ve{q..v}\\ 8006\\;`.
- From level1, a Python urllib fetch of `http://127.0.0.1:8006/flag.txt` recovered and nonce-reproduced candidate flag `FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn`. Status remains `solving` until RingZer0 browser submission confirms it.

## Dead ends
- Direct level4/level5 command-output exfil is suppressed by stdout/stderr redirection and `< /dev/null`; TTY programs, SFTP, SSH exec, prompt overwrites, and a grep timing oracle did not produce a reliable leak.
