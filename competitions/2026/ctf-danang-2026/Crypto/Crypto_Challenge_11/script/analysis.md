# QuorumVote Analysis (Crypto Challenge 11)

## 1. Challenge Overview
- **Name:** Crypto Challenge 11 (QuorumVote)
- **ID:** 135 (500 pts)
- **Category:** Crypto
- **Description:** *"QuorumVote Is Additively Homomorphic Enough To Add Whatever You Feel Like."*

## 2. Cryptographic Architecture
QuorumVote implements an encrypted voting platform using the Paillier cryptosystem:
- **Modulus $n$:** 1024-bit RSA composite $n = p \cdot q$.
- **Generator $g$:** $g = n + 1 \pmod{n^2}$.
- **Sealed Ballot (`/sealed`):** $c = E(\text{flag\_int}) = (1 + \text{flag\_int} \cdot n) r^n \pmod{n^2}$.
- **Audit Oracle (`/api/audit`):** Given ciphertext $c$, decrypts $m = D(c) \pmod n$ and returns the least significant bit (parity):
  $$\mathcal{O}(c) = m \bmod 2$$
- **Redeem Endpoint (`/api/redeem`):** Submitting $\text{flag\_int}$ in hex format returns the flag.

## 3. Mathematical Vulnerability & Exploit Formulation

### 3.1 Paillier Additive Homomorphism
Since $g = n + 1$, homomorphic addition of a plaintext constant $k \in \mathbb{Z}_n$ is simply:
$$g^k \equiv (1 + n)^k \equiv 1 + k \cdot n \pmod{n^2}$$
Given ciphertext $c = E(m)$, computing:
$$c_k = c \cdot (1 + k \cdot n) \pmod{n^2}$$
yields an encryption of:
$$D(c_k) \equiv m + k \pmod n$$

### 3.2 Parity Wrapping Oracle
The modulus $n$ is an RSA modulus (product of two odd primes), hence $n$ is strictly odd ($n \equiv 1 \pmod 2$).

Evaluating $m + k \bmod n$:
1. **If $m + k < n$ (no wrap):**
   $$D(c_k) = m + k \implies D(c_k) \bmod 2 = (m + k) \bmod 2$$
2. **If $m + k \ge n$ (wrap occurs):**
   $$D(c_k) = m + k - n \implies D(c_k) \bmod 2 = (m + k - 1) \bmod 2 \ne (m + k) \bmod 2$$

Since $P_0 = m \bmod 2$ is directly observable from $\mathcal{O}(c)$, the expected parity if no wrap occurs is $(P_0 + k) \bmod 2$.
Therefore:
$$\mathcal{O}(c_k) = (P_0 + k) \bmod 2 \iff m < n - k$$

### 3.3 Exact Binary Search
For any query threshold $mid \in [0, n - 1]$, choosing $k = n - (mid + 1)$ gives:
$$m < n - k \iff m \le mid$$
A binary search over $[0, n - 1]$ recovers the exact integer $m$ in exactly 1024 queries without any precision loss or floating-point approximation.
