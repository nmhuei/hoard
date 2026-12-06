# filter_flag  ·  Crypto

## Challenge
> You literally can't get the flag lol

`nc challs.nusgreyhats.org 37167` — source provided: `handout/server.py`.

## Handout
```
handout/
└── server.py
```

## Analysis
- Mode is **AES-PCBC** (Propagating CBC), home-rolled: enc: `c_i = E(p_i XOR state); state = p_i XOR c_i` (state starts = IV); dec: `p_i = D(c_i) XOR state; state = p_i XOR c_i`.
- Server prints `encrypted_flag = PCBC_enc(FLAG)` (hex), then offers a **decryption oracle**: submit any ciphertext of the same length; prints each 16-byte plaintext block iff `is_printable` (all bytes 32–126), else `????????????????`. Refuses only the exact `encrypted_flag`.
- The printable filter is the "you can't get it" gimmick → it's actually a chosen-ciphertext / block-shuffle oracle.
- Solved externally by teammate; flag not captured locally.

## Dead ends
- Live service `challs.nusgreyhats.org:37167` was **connection-refused** during our session (host up, neighbour ports e.g. 37267=caexor open) → service down or port rotated; exploit was ready but couldn't connect to capture flag. Teammate solved on platform instead.
- IV is unrecoverable: every PCBC plaintext block carries the IV exactly once, and the `is_printable` filter is all-or-nothing over 16 bytes → no byte-wise leak ⇒ IV unrecoverable. Final partial block (flag tail + padding, non-printable) is information-theoretically locked if flag length is not a multiple of 16.
