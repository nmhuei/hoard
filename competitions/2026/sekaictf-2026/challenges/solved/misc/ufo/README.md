# ufo  ·  misc · 263 pts

## Challenge

This app is pretty handy.

> [!NOTE]
> Wrap the solved flag in SEKAI{}

## Handout

- `misc_ufo.tar.gz`

## Analysis

- The Android app hides a five-bit `ambient_trace` path: feature handlers OR trace marks into DataStore, and `r7/m0.java` renders one 21x21 obfuscated bitmap layer for each set bit.
- Decoding and ORing the five layers gives QR version-1 data modules with the function patterns stripped; applying mask 5 and QR-L ECC recovers byte text `clankedormiscgod`.
- Wrapped per the prompt, the self-verified candidate is `SEKAI{clankedormiscgod}`.
