# Can you get the service password  ·  4 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **4** points · author **Mr.Un1k0d3r remade by sagefault**. [Challenge page](https://ringzer0ctf.com/challenges/109) (login required).

> nc challenges.ringzer0ctf.com 10109 Download the file MD5 sum: 06ca482245c6435f2b13ee56e19762e5

## Handout
```
handout/
└── 06ca482245c6435f2b13ee56e19762e5.zip
```

## Analysis
- attempt-codex-01: service is format-string vulnerable; stack qword scan recovered the service password `PassC0d3` at positional offset 59, adjacent to the `AAAABBBBCCCC` test marker.
- attempt-codex-01: bare `PassC0d3` is rejected; the working byte sequence is `PassC0d3\x87\x00\n`, which returned `FLAG-ja7q7wfm89ey2xrwb3fb5j4bc4` and was reproduced with nonce `repro-1783006541`.

## Dead ends
- attempt-codex-01: local `handout/` directory was empty, so no binary was available for offline reversing; after crashy `%s` probes, the challenge listener temporarily accepted TCP but returned EOF before the banner. It later recovered.
