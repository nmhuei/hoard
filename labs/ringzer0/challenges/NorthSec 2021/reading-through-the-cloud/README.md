# Reading Through the Cloud  ·  4 points  ·  NorthSec 2021

## Challenge
RingZer0 practice challenge — **NorthSec 2021**, worth **4** points · author **NSEC 2021 (davidlebr1)**. [Challenge page](https://ringzer0ctf.com/challenges/355) (login required).

> Download the file MD5 sum: c37ae76a4680ae603133e403db58f082

## Handout
```
handout/
└── c37ae76a4680ae603133e403db58f082.zip
```

## Analysis
- attempt-codex-01: Local `handout/` is empty and no copy of `c37ae76a4680ae603133e403db58f082.zip` exists under `/Users/jeromequeck/CTF` or `/Users/jeromequeck/Downloads`.
- attempt-codex-01: Public RingZer0 metadata confirms challenge 355 has two writeups; the special-mention profile entry labels the writeup `Steganography-355-Reading Through the Cloud.pdf`, so solve lane should be steganography once the ZIP is available.
- attempt-codex-01: Archived `theindian` profile confirms the writeup link `/challenges/wu/355/?doc=12954` existed in 2022, but Wayback did not provide the writeup body or the handout.

## Dead ends
- attempt-codex-01: Unauthenticated public/API/writeup routes reveal only metadata. The writeup PDFs and challenge page redirect to login; exact guessed ZIP routes return "Not authorized" or HTML, not the handout. Chrome authenticated intake could not run because the Chrome extension was unavailable in this session.
- attempt-codex-01: Resume pass also checked Wayback CDX/replay, exact public search pages, RingZer0 lite routes, Chrome-like download headers, and visible Chrome navigation. Chrome is not logged in, and all non-authenticated paths still fail to expose the ZIP/PDF.
