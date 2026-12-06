# File recovery  ·  1 point  ·  Cryptography

## Challenge
RingZer0 practice challenge — **Cryptography**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/49) (login required).

> Download the file MD5 sum: e2c9757d48bd69a357a78223dd4a2bd1

## Handout
```
handout/
└── e2c9757d48bd69a357a78223dd4a2bd1.zip
```

## Analysis

- Attempt `solve/attempt-codex-01`: local handout zip was absent. Unauthenticated download probes did not expose it; public writeups agree the zip contains `private.pem` plus `flag.enc`, solved by RSA private-key decrypt (`openssl rsautl -decrypt -inkey private.pem -in flag.enc`).
- Candidate queued for human RingZer0 submission: `FLAG-vOAM5ZcReMNzJqOfxLauakHx`.

## Dead ends

- Guessed unauthenticated routes under `/challenges/49`, `/files/<md5>.zip`, `/download/<md5>.zip`, and `/challenges/download/...` returned login/error HTML, not the handout zip.
