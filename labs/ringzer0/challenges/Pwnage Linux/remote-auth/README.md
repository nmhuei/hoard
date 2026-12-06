# Remote Auth  ·  2 points  ·  Pwnage Linux

## Challenge
RingZer0 practice challenge — **Pwnage Linux**, worth **2** points · author **NSEC 2015**. [Challenge page](https://ringzer0ctf.com/challenges/181) (login required).

> nc challenges.ringzer0ctf.com 10181 Download the file MD5 sum: 5925aa85f2884be6e84cda12342d4d2b

## Handout
```
handout/
└── 5925aa85f2884be6e84cda12342d4d2b.zip
```

## Analysis
- attempt-codex-01: local handout zip is absent despite README listing it; tree-wide search did not find `5925aa85f2884be6e84cda12342d4d2b.zip`.
- attempt-codex-01: service initially showed `[CRISCO Shell v.1] - Rao Management System` / `Rao password:>`; short wrong inputs loop with `Rao says you're wrong!`.
- attempt-codex-01: inputs around 48+ bytes change behavior and suppress the wrong-password loop, but command-after-overflow probes produced no shell output before the service began closing immediately on connect.
- attempt-codex-01 resume: searched local RingZer0 archives for exact MD5/banner/source strings; no Remote Auth handout/source was found. The only Rao-named hit (`raobash` from another reverse challenge) is unrelated bash-derived material.

## Dead ends
- attempt-codex-01: read-only unauthenticated handout URL guesses and browser-like headers returned RingZer0 login/download-center HTML, not the zip.
- attempt-codex-01: public API probes for challenge 181 returned no useful metadata. Resume path is authenticated handout intake or retry service after route health recovers, then reverse the binary instead of continuing blind probes.
- attempt-codex-01 resume: exact local cache search and GitHub code search for the MD5/banner strings found no copy. DNS has only IPv4 `45.45.148.200`; service still immediately closes on connect.
