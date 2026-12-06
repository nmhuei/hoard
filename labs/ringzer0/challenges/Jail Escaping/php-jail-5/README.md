# PHP Jail 5  ·  6 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **6** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/227) (login required).

> User: level5 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10227

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10227

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 chained through PHP Jail 4 using the PHP Jail 3 flag/password, then used a quote-free PHP string-XOR primitive to bypass PHP Jail 5's filter. Undefined bareword constants are XORed into a leading-space-prefixed `file_get_contents` and path string, then `ltrim(...)` removes the prefix before the dynamic call.
- Fresh sandbox verification reproduced candidate `FLAG-81M2544kLM9nxBJCfMG2ET8329Lo1qqZ` with nonce `VERIFY-phpjail5-final-1783030000`; queued for human RingZer0 submission.

## Dead ends
- Quoted octal callables fail on PHP Jail 4/5 because the jail filter sees raw quote characters.
- Heredoc-octal payloads do not fit this line-oriented SSH jail; each line is evaluated separately, causing parse errors.
