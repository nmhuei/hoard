# Writeup: Crypto Challenge 12 (NacreDH)

## Summary
- **Challenge:** NacreDH (Crypto Challenge 12)
- **Points:** 500
- **Category:** Crypto / Diffie-Hellman / Smooth Order Subgroup / Pohlig-Hellman

## Method
1. The target provides a 2048-bit prime $p_{comp}$ for compatibility testing.
2. Factoring $p_{comp} - 1$ reveals it is completely smooth:
   $$p_{comp} - 1 = 2^{1477} \times 3^6 \times \prod_{q \in \text{primes} \le 283} q^2 \times 593149$$
3. Three compatibility profiles give 3 public keys with bases whose orders factor into small primes ($\le 283$).
4. Computing discrete logarithms in the prime-power subgroups via Pohlig-Hellman and combining congruences via Chinese Remainder Theorem (CRT) reconstructs the full 512-bit private key $k$ (557 bits of CRT capacity).
5. Using $k$, the Group 14 licence shared secret $S = (\text{client\_pub})^k \pmod{p_{lic}}$ is derived.
6. Passing $S$ through HKDF-SHA256 generates the AES-256 key, which decrypts `flag.enc` via AES-256-GCM.

## Flag
`flag{4ec2c1ea-651e-47a3-9913-1e2aaa81888c}`
