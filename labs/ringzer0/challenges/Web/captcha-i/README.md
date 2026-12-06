# Captcha I  ·  2 points  ·  Web

## Challenge
RingZer0 practice challenge — **Web**, worth **2** points · author **SynneR**. [Challenge page](https://ringzer0ctf.com/challenges/138) (login required).

> Go to this challenge

Connect / go to:
- http://challenges.ringzer0ctf.com:10138

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 reproduced the Captcha I weakness: `form1.php` embeds the current captcha answer in client-side JavaScript as `if (A == "...")`; `solve/attempt-codex-01/submit_captcha1.py` parses that fresh token and POSTs it in the same PHP session.
- The token changes every page load, so the solve path is dynamic extraction from `form1.php`, not a fixed answer.

## Dead ends
- The challenge service endpoint `/captcha1.php` returns only four newlines for correct, wrong, and variant POSTs; no `FLAG-*` is exposed by the public service response.
- The account-bound RingZer0 challenge page requires login; this attempt had no `RINGZERO_COOKIE`, and Chrome-control was unavailable, so the logged-in `FLAG-*` could not be read.
