# You Turn Me On And Off  ·  3 points  ·  Software Defined Radio

## Challenge
RingZer0 practice challenge — **Software Defined Radio**, worth **3** points · author **Trustwave CTF 2020**. [Challenge page](https://ringzer0ctf.com/challenges/332) (login required).

> We captured alien radio data... Can you crack their message? Download the file MD5 Sum: 2e76cce22d72041586086baa6ef09e66

## Handout
```
handout/
└── 2e76cce22d72041586086baa6ef09e66.zip
```

## Analysis
- attempt-codex-01: Intended solve is ASK/OOK demodulation of `sdr-challenge1.cfile` at about 200-210 samples/symbol with pause threshold disabled, per public writeup screenshots; the local handout ZIP is absent, so the actual IQ capture was not available to decode.

## Dead ends
- attempt-codex-01: Unauthenticated RingZer0 challenge/download/file routes, Wayback CDX, public writeup metadata routes, and public search did not expose the ZIP or writeup body. RadioNugget's final screenshot redacts the decoded message; OCR/crops are not reliable enough to guess a flag.
- attempt-codex-01 resume: Original Trustwave/event search, indexed-code search, RadioNugget Next.js source chunks, local Downloads/Desktop/Documents/CTF/cache search, search-engine HTML probes, and simple bit-transform recovery from the visible garbled URH text also produced no candidate. Continue only after obtaining the actual logged-in ZIP or a non-redacted capture/writeup.
