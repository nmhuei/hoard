# PHP Jail 3  ·  3 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **3** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/225) (login required).

> User: level3 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10225

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10225

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 recovered the missing PHP Jail 2 prerequisite flag/password first: `FLAG-YlxV8cCg84zvUtt595dla5un9EW57BCL`.
- PHP Jail 3 source bans `` ` ``, `.`, `$`, `/`, letters `a|c|s`, plus `require|include`; the custom `php.ini` disables common shell functions and some file helpers.
- The successful bypass uses PHP 7 callable-expression syntax from an escaped string literal, so no `$` variable function is needed and banned letters/path bytes are represented as octal escapes. The working payload calls escaped `file_get_contents` on escaped `/home/level3/flag.txt`.

## Dead ends
- Raw PHP2 octal escapes failed because the wrapper stripped one backslash layer before eval; double escaping was required.
- PHP3 variable-function payloads from PHP Jail 2 no longer fit because `$` is filtered.
