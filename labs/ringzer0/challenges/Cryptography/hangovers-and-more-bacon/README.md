# Hangovers and more: Bacon   ·  3 points  ·  Cryptography

## Challenge
RingZer0 practice challenge — **Cryptography**, worth **3** points · author **SynneR**. [Challenge page](https://ringzer0ctf.com/challenges/114) (login required).

> VoiCI unE SUpeRbe reCeTtE cONcontee pAR un GrouPe d'ArtistEs culinaiRe, dONT le BOn Gout et lE SeNs de LA cLasSe n'est limIteE qUe par LE nombre DE cAlOries qU'ils PeUVEnt Ingurgiter. Ces virtuoses de la friteuse vous presente ce petit clip plein de gout savoureux !! We hijack the Bacon Bacon Truck in San Francisco! The cure for your worst Hangovers and more: Bacon True: Science says so

## Handout
```
handout/    (none — self-contained / remote challenge)
```

## Analysis
- Codex attempt 01 decoded the mixed-case quote as Bacon's cipher with upper-case bits set to `1`, offset 0, 26-letter alphabet. The plaintext begins `THEFLAGISBACONANDJACKDANIELS`; padding/noise follows once normal-case prose dominates.
- Candidate flag queued for human RingZer0 submission: `FLAG-BACONANDJACKDANIELS`. Reproduced by `solve/attempt-codex-01/solve.py` with nonce `hangovers-bacon-codex01-1783025059`.

## Dead ends
