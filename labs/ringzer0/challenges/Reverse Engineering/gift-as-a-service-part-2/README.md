# Gift as a Service Part 2  ·  2 points  ·  Reverse Engineering

## Challenge
RingZer0 practice challenge — **Reverse Engineering**, worth **2** points · author **H0H0H0 Day (R0 team)**. [Challenge page](https://ringzer0ctf.com/challenges/346) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10346/

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 recovered a candidate flag by abusing the `make.php` `command` parameter. The filter blocks literal spaces/metacharacters and many letters, but newline still separates shell commands and tab still separates argv.
- The injected command used shell bracket globs to spell `/bin/cat /flag.txt` without blocked literal characters, then `solve/attempt-codex-01/solve.py` regex-extracted `FLAG-94103323df8b33e0bb6b5c26c7dab40d` from the response.
- Verification: fresh sandbox run of `solve.py --nonce codex-1783030631-8633` echoed the nonce and reproduced the same flag. `meta.yml` is set with the candidate while status remains `solving` pending human RingZer0 submission.

## Dead ends
- Supplying the leaked phrase `santaandelvesbelieveinyou` as `promo`, `code`, `pattern`, or literal argv did not unlock the binary; literal use is blocked by the leaked regex.
- Broad glob promo patterns such as `[!-~]` repeated to the phrase length returned `Invalid promo code`.
