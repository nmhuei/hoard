# PHP Jail 4  ·  4 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **4** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/226) (login required).

> User: level4 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10226

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10226

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved the prerequisite chain first: PHP Jail 3 used PHP Jail 2 flag `FLAG-YlxV8cCg84zvUtt595dla5un9EW57BCL` as password and recovered level3 flag `FLAG-D6jg9230H05II3ri5QB7L9166gG73l8H` with `highlight_file()` plus a double-escaped octal path.
- PHP Jail 4 bans raw quotes, backtick, dot, dollar, slash, `a`, `c`, `s`, `require`, and `include`, while disabling common file/shell functions. The winning payload uses PHP 7 undefined constants as strings and string XOR to synthesize `/home/level4/flag.txt` without raw banned bytes: `highlight_file(bPVTPbTPBPTbbPTPPbBHB^M8995M85458VM6817L606);`.
- Candidate flag locally nonce-reproduced from the sandbox with `VERIFY-phpjail4-fresh-1783011444`: `FLAG-X9uF51b0X570f616897kLN3It3K6m63c`.

## Dead ends
- Direct `readfile`, absolute paths, hex/octal strings with raw quotes, and shell-separator probes were blocked by the level4 filter/evaluator path.
