# Efficient DSA Algorithm  ·  Crypto · 424 pts

## Challenge

I designed a parallelizable DSA scheme with a very good ephemeral key generation scheme, and now everyone will be able to securely sign messages with it! What could possibly go wrong?

## Handout

- `dist-efficient_dsa_algorithm.zip`

## Analysis

- Codex attempt `solve/attempt-codex-01/solve.py` recovers the 32-bit LFSR mask from the 96 leaked output bits, extends the stream to get the next 256-bit DSA nonce, derives the private key with `d = (s*k - z) / r mod n`, and decrypts the SHA256(private-key)-XOR ciphertext. It self-checks both `x(k*G) == r` and `d*G == public_key` before printing the flag.
- Nonce-gated sandbox rerun reproduced `grey{LFSR_i5_n0t_4_C5PRNG_at_aL1!!!}` with marker `codex-efficient-dsa-1782743435-2617`; candidate is recorded in `meta.yml` pending human-only submission.
