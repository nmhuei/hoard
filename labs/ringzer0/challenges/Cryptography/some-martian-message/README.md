# Some martian message  ·  1 point  ·  Cryptography

## Challenge
RingZer0 practice challenge — **Cryptography**, worth **1** point · author **Mr.Un1k0d3r**. [Challenge page](https://ringzer0ctf.com/challenges/25) (login required).

> SYNTPrfneVfPbbyOhgAbgFrpher

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 solved the self-contained ciphertext as ROT13 / Caesar shift 13: `SYNTPrfneVfPbbyOhgAbgFrpher` -> `FLAGCesarIsCoolButNotSecure`, yielding RingZer0-format candidate `FLAG-CesarIsCoolButNotSecure`.
- Self-verification reproduced the candidate with nonce `codex-martian-vf-tool-1` in the sandbox verifier. The verifier confidence is `low` only because its format checker fell back to stale `SEKAI{...}` instead of this comp's `FLAG-...`.
