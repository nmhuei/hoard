# PHP Jail 2  ·  2 points  ·  Jail Escaping

## Challenge
RingZer0 practice challenge — **Jail Escaping**, worth **2** points · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/224) (login required).

> User: level2 Password is the previous jail challenge flag ssh challenges.ringzer0ctf.com port 10224

Connect / go to:
- https://ringzer0ctf.com/ssh://challenges.ringzer0ctf.com:10224

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved via SSH as `level2` using the PHP Jail 1 flag/password `FLAG-sW66QEY4y6724723c7w1i0oMt179E75y`.
- Jail source blocks raw `/`, `a`, `c`, `s`, `require`, `include`, `flag`, `eval`, and `file`, then `eval`s the input. Bypass used a variable function call and doubled transport backslashes so PHP receives octal escapes: `$f="\\162\\145\\141\\144\\146\\151\\154\\145";$f("\\057\\150\\157\\155\\145\\057\\154\\145\\166\\145\\154\\062\\057\\146\\154\\141\\147\\056\\164\\170\\164");`
- Candidate flag reproduced twice from the challenge service, second run with nonce `VERIFY-phpjail2-81cb41a0138a7574`: `FLAG-YlxV8cCg84zvUtt595dla5un9EW57BCL`.

## Dead ends
- Stale candidate `FLAG-sDaNNNnk9Uye9tI6JN9q2a0Fe26N3L7x` failed SSH authentication for `level2`.
- Single-backslash octal payload reached `eval` but the wrapper stripped escapes before PHP string decoding, causing an undefined numeric function name; doubled transport backslashes fixed it.
