# I made a dd of Agent Smith usb key  ·  1 point  ·  Forensics

## Challenge
RingZer0 practice challenge — **Forensics**, worth **1** point · author **Cedrick Chaput**. [Challenge page](https://ringzer0ctf.com/challenges/20) (login required).

> Download the file MD5 sum: c32769969ef586f7e7c49b20bc5753fb

## Handout
```
handout/
└── c32769969ef586f7e7c49b20bc5753fb.zip
```

## Analysis
- Codex attempt 01: ZIP expands to ext2 image `86b265d37d1fc10b721a2accae04a60d`; deleted inode `<12>` contains `FLAG-ggmgk05096`. `solve/attempt-codex-01/solve.py` reproduces the candidate from the ZIP with a nonce.

## Dead ends
- None yet.
