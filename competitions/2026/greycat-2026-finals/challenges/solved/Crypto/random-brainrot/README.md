# random_brainrot  ·  Crypto · 900 pts

## Challenge

**Remote:** `nc challs.nusgreyhats.org 34067`

six sevennnnnn

## Handout

- `dist-random_brainrot.zip`

## Analysis

- Codex `attempt-codex-01`: zero-plaintext encryption gives `c_i = floor(256*x_i) xor SECRET[i mod 16]`; intersecting adjacent logistic-map byte interval constraints across each residue modulo 16 recovers the 16-byte `SECRET`, and sending it to the same live connection returns the flag.
