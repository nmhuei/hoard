# Bash Jail 6  ·  8 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **8** points · author **Garigouster**. [Challenge page](https://ringzer0ctf.com/challenges/253) (login required).

> User: level6 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10253

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10253

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- attempt-codex-01 confirmed login with prior Bash Jail 5 candidate password `FLAG-PcttpB5gR3faGUnuf6i1VP90ZMj42IEn`. The live wrapper runs `/bin/bash -c "$input" </dev/null &>/dev/null`, and the effective filter allows only `aghijlmnoquvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_.[]=+ `; slash, glob star/question, `$`, redirection, braces, parentheses, and `bcdefkprst` are blocked.
- Level1 can inspect only metadata for `/home/level6`: it is `drwxr-x--- root:level6`, so level1 cannot traverse/read the directory. Level6 home also is not writable, so copying the flag to a simple filename with `uniq ... A` did not produce a usable cross-user artifact.

## Dead ends
- Direct HTTP-server lanes (`python3 -m http.server`, `python -m SimpleHTTPServer`, `php -S`, `busybox httpd`, `ruby -run -e httpd`) failed under the live level6 filter.
- TTY-reader/broadcaster commands with allowed names were missing or non-leaking: `vim`, `vi`, `nano`, `man`, `wall`, `lynx`, `w3m`, `mail`, `login`, `whoami`, `join`, `nl`, `ul`.
