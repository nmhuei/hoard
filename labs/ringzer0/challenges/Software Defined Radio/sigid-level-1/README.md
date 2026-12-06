# SigID Level 1  ·  1 point  ·  Software Defined Radio

## Challenge
RingZer0 practice challenge — **Software Defined Radio**, worth **1** point · author **Guenael**. [Challenge page](https://ringzer0ctf.com/challenges/136) (login required).

> Download the file MD5 sum: 2d4cbed23f333ae6e01f57d949354466

## Handout
```
handout/
└── 2d4cbed23f333ae6e01f57d949354466.zip
```

## Analysis
- Codex attempt 01: local `handout/` was empty; public writeups for challenge 136 agree the original `.ogg` spectrogram contains an Aztec/QR-like code whose decoded validation text is `mathsRulesTheUniverse`. Candidate was nonce-reproduced from the cross-check script, but marked low confidence because it was not derived from the missing local handout and does not match the broad RingZer0 `FLAG-...` pattern.
