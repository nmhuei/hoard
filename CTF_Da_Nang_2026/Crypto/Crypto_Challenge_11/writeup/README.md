# Writeup: Crypto Challenge 11 (QuorumVote)

## Summary
- **Challenge:** QuorumVote (Crypto Challenge 11)
- **Points:** 500
- **Category:** Crypto / Paillier Cryptosystem / Parity Oracle / Binary Search

## Method
1. QuorumVote exposes a Paillier encrypted tallying service with $g = n + 1 \pmod{n^2}$.
2. The `/api/audit` endpoint acts as a parity oracle: $\mathcal{O}(c) = D(c) \bmod 2$.
3. Using Paillier's additive homomorphism, multiplying $c$ by $1 + k \cdot n \pmod{n^2}$ adds $k$ to the underlying plaintext.
4. Because the modulus $n$ is odd, whenever $m + k \ge n$, modular reduction flips the parity:
   $$(m + k - n) \bmod 2 \ne (m + k) \bmod 2$$
5. Setting $k = n - (mid + 1)$ tests whether $m \le mid$ in a single query.
6. A 1024-step binary search directly recovers the full integer $m = \text{flag\_int}$ in under 60 seconds.
7. Submitting $m$ to `/api/redeem` yields the flag.

## Flag
`flag{342d4d57-4057-44e6-8b6c-323e6b286412}`
