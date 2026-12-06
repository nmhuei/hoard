# Talking to the Sun  ·  whale120 · 500 pts

## Challenge

**Remote:** `https://nhnc-whale.whale-tw.com/`

Easy one, all you need is to sing a song  
**Make sure you already local solved the challenge then go to the instancer**  
Instancer available via: [https://nhnc-whale.whale-tw.com/](https://nhnc-whale.whale-tw.com/)

## Handout

- `dist.zip`

## Analysis

- attempt-codex-03: solved locally and on a fresh instance via ECDSA nonce-prefix leakage. Long distinct registration emails collide after `stored_account()` truncation, so the app signs many messages for the same stored account; `nonce_for_account()` then reuses a 384-bit SHA-384 nonce prefix with only a 128-bit random tail. LLL/Babai recovery of the signing scalar allowed forging an admin token for `whale@whale-tw.com`; live `/api/verify` returned a nonce-verified candidate flag.

## Dead ends

- attempt-codex-03: visual/LSB-plane pass over bundled `background.jpg` and `logo.png` found no candidate flag: decoded pixel LSBs, PNG raw/unfiltered RGBA bitstreams, JPEG raw byte LSBs, bit-plane contact sheets, binwalk/strings/stegseek checks, and enhanced visible-text crops were all negative.
